"""
Logique partagée : déterminer qui participe à un repas.

Un participant = le cuisinier OU un convive inscrit. Utilisé par le chat (accès
au fil de discussion) et par les notations (qui peut noter qui).
"""

from sqlalchemy.orm import Session

from app.models import Meal, Registration


def is_participant(db: Session, meal: Meal, user_id: int) -> bool:
    """Vrai si l'utilisateur est le cuisinier ou un convive inscrit du repas."""
    if meal.cuisinier_id == user_id:
        return True
    inscription = (
        db.query(Registration)
        .filter(Registration.repas_id == meal.id, Registration.convive_id == user_id)
        .first()
    )
    return inscription is not None
