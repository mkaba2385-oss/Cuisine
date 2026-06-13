"""
Routeur des profils utilisateurs : réputation (note moyenne + nombre d'avis).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import User, Rating
from app.schemas.rating import Reputation, UserProfile

router = APIRouter(prefix="/users", tags=["Utilisateurs"])


def _compute_reputation(db: Session, user: User) -> dict:
    """Calcule la note moyenne et le nombre d'avis reçus par un utilisateur."""
    moyenne, nombre = (
        db.query(func.avg(Rating.valeur), func.count(Rating.id))
        .filter(Rating.note_id == user.id)
        .one()
    )
    return {
        "user_id": user.id,
        "nom": user.nom,
        "note_moyenne": round(float(moyenne), 2) if moyenne is not None else None,
        "nombre_avis": nombre,
    }


@router.get("/{user_id}/reputation", response_model=Reputation)
def get_reputation(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Renvoie la réputation (note moyenne + nombre d'avis) d'un utilisateur."""
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Utilisateur introuvable")
    return _compute_reputation(db, user)


@router.get("/{user_id}", response_model=UserProfile)
def get_profile(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Profil public : réputation + liste des avis reçus (avec commentaires)."""
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Utilisateur introuvable")
    rep = _compute_reputation(db, user)
    avis = db.query(Rating).filter(Rating.note_id == user_id).all()
    return {**rep, "avis_recus": avis}
