"""
Package des modèles SQLAlchemy.

Importer ce package suffit à enregistrer TOUS les modèles sur Base.metadata.
C'est indispensable pour qu'Alembic "voie" les tables et génère les migrations
(autogenerate). On importe donc ce package dans alembic/env.py.
"""

from app.database import Base
from app.models.user import User
from app.models.meal import Meal
from app.models.registration import Registration
from app.models.message import Message
from app.models.rating import Rating

__all__ = ["Base", "User", "Meal", "Registration", "Message", "Rating"]
