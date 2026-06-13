"""
Routeur des notations : noter après un repas passé.

Règles :
- on ne peut noter qu'APRÈS le repas (date passée) ;
- seuls les PARTICIPANTS effectifs peuvent noter, et seulement dans le sens
  cuisinier ⇄ convive (un convive note le cuisinier, le cuisinier note les
  convives) ;
- une seule note par couple (noteur, noté, repas) — pas de doublon.
"""

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import User, Meal, Rating
from app.participants import is_participant
from app.schemas.rating import RatingCreate, RatingRead

router = APIRouter(tags=["Notations"])


@router.post(
    "/meals/{meal_id}/ratings",
    response_model=RatingRead,
    status_code=status.HTTP_201_CREATED,
)
def create_rating(
    meal_id: int,
    payload: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Crée une note. L'utilisateur connecté est le noteur."""
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Repas introuvable")

    # 1) Le repas doit avoir eu lieu (date passée).
    if meal.date_heure > datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="On ne peut noter qu'après le repas",
        )

    # 2) Le noteur doit être un participant.
    if not is_participant(db, meal, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Seuls les participants du repas peuvent noter",
        )

    # 3) On ne se note pas soi-même.
    if payload.note_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vous ne pouvez pas vous noter vous-même",
        )

    # 4) La personne notée doit aussi avoir participé.
    if not is_participant(db, meal, payload.note_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La personne notée n'a pas participé à ce repas",
        )

    # 5) Sens autorisé : cuisinier <-> convive uniquement (le couple doit
    #    impliquer le cuisinier). Deux convives ne se notent pas entre eux.
    if meal.cuisinier_id not in (current_user.id, payload.note_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Seules les notes entre le cuisinier et un convive sont permises",
        )

    # 6) Pas de doublon (vérifié aussi par la contrainte d'unicité en base).
    doublon = (
        db.query(Rating)
        .filter(
            Rating.noteur_id == current_user.id,
            Rating.note_id == payload.note_id,
            Rating.repas_id == meal_id,
        )
        .first()
    )
    if doublon:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Vous avez déjà noté cette personne pour ce repas",
        )

    rating = Rating(
        valeur=payload.valeur,
        commentaire=payload.commentaire,
        noteur_id=current_user.id,
        note_id=payload.note_id,
        repas_id=meal_id,
    )
    db.add(rating)
    db.commit()
    db.refresh(rating)
    return rating


@router.get("/meals/{meal_id}/ratings", response_model=list[RatingRead])
def list_meal_ratings(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Liste les notes d'un repas (participants seulement).

    Sert notamment au frontend pour savoir qui l'utilisateur a déjà noté.
    """
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Repas introuvable")
    if not is_participant(db, meal, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Réservé aux participants du repas",
        )
    return db.query(Rating).filter(Rating.repas_id == meal_id).all()
