"""
Routeur du cœur métier : repas, inscriptions et répartition des coûts.

Toutes les routes sont protégées par JWT (Depends(get_current_user)).

Repas (CRUD) :
- POST   /meals                       créer un repas (l'auteur devient cuisinier)
- GET    /meals                       lister les repas
- GET    /meals/{id}                  détail d'un repas (+ répartition + convives)
- PUT    /meals/{id}                  modifier SON propre repas
- DELETE /meals/{id}                  supprimer SON propre repas

Inscriptions :
- POST   /meals/{id}/register         s'inscrire (refus si complet / déjà inscrit)
- DELETE /meals/{id}/register         se désinscrire
- GET    /meals/{id}/registrations    lister les convives d'un repas

Répartition des coûts : calculée à la volée dans le détail du repas (pas de
paiement réel ; on affiche seulement les montants).
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import User, Meal, Registration
from app.schemas.meal import (
    MealCreate,
    MealUpdate,
    MealRead,
    MealListItem,
    MealDetail,
    RegistrationRead,
    Repartition,
    ConviveRead,
)

router = APIRouter(prefix="/meals", tags=["Repas"])


# --- Fonctions utilitaires ---

def _get_meal_or_404(meal_id: int, db: Session) -> Meal:
    """Récupère un repas ou lève une erreur 404 s'il n'existe pas."""
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Repas introuvable",
        )
    return meal


def _build_detail(meal: Meal) -> MealDetail:
    """Construit la vue détaillée d'un repas, calcul de répartition inclus.

    Règle de répartition (sans paiement réel) :
    - chaque convive contribue à hauteur du prix par personne fixé par le cuisinier ;
    - le coût total collecté = prix par personne x nombre d'inscrits actuels.
    Le résultat dépend donc bien du nombre d'inscrits du moment.
    """
    nombre_inscrits = len(meal.inscriptions)
    places_restantes = meal.nombre_max_convives - nombre_inscrits
    prix = float(meal.prix_par_personne)
    cout_total = round(prix * nombre_inscrits, 2)

    repartition = Repartition(
        prix_par_personne=prix,
        nombre_inscrits=nombre_inscrits,
        places_restantes=places_restantes,
        cout_total=cout_total,
        contribution_par_convive=prix,
    )
    return MealDetail(
        **MealRead.model_validate(meal).model_dump(),
        cuisinier=ConviveRead.model_validate(meal.cuisinier),
        nombre_inscrits=nombre_inscrits,
        places_restantes=places_restantes,
        complet=places_restantes <= 0,
        repartition=repartition,
        convives=[ConviveRead.model_validate(i.convive) for i in meal.inscriptions],
    )


# --- Repas (CRUD) ---

@router.post("", response_model=MealRead, status_code=status.HTTP_201_CREATED)
def create_meal(
    payload: MealCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Crée un repas. L'utilisateur connecté en devient le cuisinier."""
    meal = Meal(**payload.model_dump(), cuisinier_id=current_user.id)
    db.add(meal)
    db.commit()
    db.refresh(meal)
    return meal


@router.get("", response_model=List[MealListItem])
def list_meals(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Liste tous les repas (triés par date), enrichis du statut de l'utilisateur."""
    meals = db.query(Meal).order_by(Meal.date_heure).all()
    # Ensemble des repas où l'utilisateur connecté est inscrit (une seule requête).
    inscrit_ids = {
        r.repas_id
        for r in db.query(Registration).filter(Registration.convive_id == current_user.id).all()
    }
    items = []
    for m in meals:
        nombre_inscrits = len(m.inscriptions)
        places_restantes = m.nombre_max_convives - nombre_inscrits
        items.append(MealListItem(
            **MealRead.model_validate(m).model_dump(),
            nombre_inscrits=nombre_inscrits,
            places_restantes=places_restantes,
            complet=places_restantes <= 0,
            est_cuisinier=(m.cuisinier_id == current_user.id),
            est_inscrit=(m.id in inscrit_ids),
        ))
    return items


@router.get("/{meal_id}", response_model=MealDetail)
def get_meal(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Détail d'un repas, avec calcul de répartition et liste des convives."""
    meal = _get_meal_or_404(meal_id, db)
    return _build_detail(meal)


@router.put("/{meal_id}", response_model=MealRead)
def update_meal(
    meal_id: int,
    payload: MealUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Modifie un repas. Réservé à son cuisinier (sinon 403)."""
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous ne pouvez modifier que vos propres repas",
        )
    data = payload.model_dump(exclude_unset=True)  # uniquement les champs fournis
    # Cas limite : on ne peut pas fixer un maximum inférieur au nombre d'inscrits.
    if "nombre_max_convives" in data and data["nombre_max_convives"] < len(meal.inscriptions):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Le nombre maximum ne peut être inférieur au nombre d'inscrits actuels",
        )
    for champ, valeur in data.items():
        setattr(meal, champ, valeur)
    db.commit()
    db.refresh(meal)
    return meal


@router.delete("/{meal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meal(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Supprime un repas. Réservé à son cuisinier (sinon 403)."""
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous ne pouvez supprimer que vos propres repas",
        )
    db.delete(meal)  # cascade -> supprime aussi inscriptions, messages, notes liés
    db.commit()
    return None


# --- Inscriptions ---

@router.post(
    "/{meal_id}/register",
    response_model=RegistrationRead,
    status_code=status.HTTP_201_CREATED,
)
def register_to_meal(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Inscrit l'utilisateur connecté comme convive d'un repas.

    Cas limites gérés :
    - repas inexistant -> 404 ;
    - le cuisinier ne peut pas s'inscrire à son propre repas -> 400 ;
    - déjà inscrit -> 409 ;
    - repas complet -> 409.
    """
    meal = _get_meal_or_404(meal_id, db)

    if meal.cuisinier_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Le cuisinier ne peut pas s'inscrire à son propre repas",
        )

    deja_inscrit = (
        db.query(Registration)
        .filter(Registration.repas_id == meal_id, Registration.convive_id == current_user.id)
        .first()
    )
    if deja_inscrit:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Vous êtes déjà inscrit à ce repas",
        )

    if len(meal.inscriptions) >= meal.nombre_max_convives:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ce repas est complet",
        )

    inscription = Registration(
        convive_id=current_user.id,
        repas_id=meal_id,
        statut="confirmee",
    )
    db.add(inscription)
    db.commit()
    db.refresh(inscription)
    return inscription


@router.delete("/{meal_id}/register", status_code=status.HTTP_204_NO_CONTENT)
def unregister_from_meal(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Désinscrit l'utilisateur connecté d'un repas (404 s'il n'était pas inscrit)."""
    inscription = (
        db.query(Registration)
        .filter(Registration.repas_id == meal_id, Registration.convive_id == current_user.id)
        .first()
    )
    if inscription is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vous n'êtes pas inscrit à ce repas",
        )
    db.delete(inscription)
    db.commit()
    return None


@router.get("/{meal_id}/registrations", response_model=List[RegistrationRead])
def list_registrations(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Liste les convives inscrits à un repas."""
    meal = _get_meal_or_404(meal_id, db)
    return meal.inscriptions
