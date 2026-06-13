"""
Modèle Message — un message du chat de groupe d'un repas.

Chaque message a un auteur (User) et appartient à un repas (Meal) : c'est ce qui
permettra, à l'étape chat, d'afficher le fil de discussion propre à chaque repas.
"""

from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    contenu = Column(Text, nullable=False)
    # server_default=func.now() : la base remplit automatiquement l'horodatage
    # à l'insertion (heure du serveur), sans avoir à le fournir côté code.
    horodatage = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    auteur_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)

    # --- Relations ---
    auteur = relationship("User", back_populates="messages")
    repas = relationship("Meal", back_populates="messages")
