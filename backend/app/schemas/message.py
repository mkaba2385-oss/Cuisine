"""
Schémas Pydantic pour les messages de chat.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuteurRead(BaseModel):
    """Auteur d'un message (vue minimale)."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str


class MessageRead(BaseModel):
    """Un message tel que renvoyé par l'API (historique) ou diffusé en direct."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    contenu: str
    horodatage: datetime
    auteur: AuteurRead
