"""
Modèle Registration — l'inscription d'un convive à un repas.

C'est la TABLE D'ASSOCIATION entre User (le convive) et Meal (le repas) :
elle matérialise le lien "tel utilisateur participe à tel repas", avec un statut.
"""

from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True)
    # Le convive (User) et le repas (Meal) reliés par cette inscription.
    convive_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)
    # Statut de l'inscription : "en_attente", "confirmee" ou "annulee".
    statut = Column(String(20), nullable=False, default="en_attente")

    # --- Relations ---
    convive = relationship("User", back_populates="inscriptions")
    repas = relationship("Meal", back_populates="inscriptions")

    # Un même convive ne peut s'inscrire qu'UNE seule fois à un repas donné.
    __table_args__ = (
        UniqueConstraint("convive_id", "repas_id", name="uq_inscription_convive_repas"),
    )
