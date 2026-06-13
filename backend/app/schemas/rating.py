"""
Schémas Pydantic pour les notations et la réputation des utilisateurs.
"""

from typing import List, Optional

from pydantic import BaseModel, Field, ConfigDict


class RatingCreate(BaseModel):
    """Données pour donner une note (POST /meals/{id}/ratings).

    Le noteur est l'utilisateur connecté ; `note_id` est la personne notée.
    """
    note_id: int                       # utilisateur noté
    valeur: int = Field(ge=1, le=5)    # note de 1 à 5
    commentaire: Optional[str] = None


class UserMini(BaseModel):
    """Vue minimale d'un utilisateur (noteur / noté)."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str


class RatingRead(BaseModel):
    """Une note telle que renvoyée par l'API."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    valeur: int
    commentaire: Optional[str] = None
    repas_id: int
    noteur: UserMini
    note: UserMini


class Reputation(BaseModel):
    """Réputation d'un utilisateur : note moyenne et nombre d'avis."""
    user_id: int
    nom: str
    note_moyenne: Optional[float] = None   # None si aucun avis
    nombre_avis: int


class UserProfile(Reputation):
    """Profil public : réputation + avis reçus (avec commentaires)."""
    avis_recus: List[RatingRead]
