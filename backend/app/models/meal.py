"""
Modèle Meal — un repas proposé par un cuisinier.

Un repas appartient à un cuisinier (User), reçoit des inscriptions (Registration),
des messages de chat (Message) et des notes (Rating).
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    DateTime,
    Numeric,
    ForeignKey,
)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship

from app.database import Base


class Meal(Base):
    __tablename__ = "meals"

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    # timezone=True : on stocke la date/heure avec fuseau (bonne pratique).
    date_heure = Column(DateTime(timezone=True), nullable=False)
    # Localisation du repas (affichage sur la carte Leaflet).
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    # Numeric(10, 2) : type exact pour de l'argent (évite les arrondis des floats).
    prix_par_personne = Column(Numeric(10, 2), nullable=False)
    nombre_max_convives = Column(Integer, nullable=False)
    # Listes natives PostgreSQL (plusieurs valeurs par champ).
    allergenes = Column(ARRAY(String), nullable=True)
    regimes_compatibles = Column(ARRAY(String), nullable=True)

    # Clé étrangère vers le cuisinier (User) qui propose le repas.
    cuisinier_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # --- Relations ---
    cuisinier = relationship("User", back_populates="meals_cuisines")
    inscriptions = relationship(
        "Registration",
        back_populates="repas",
        cascade="all, delete-orphan",
    )
    messages = relationship(
        "Message",
        back_populates="repas",
        cascade="all, delete-orphan",
    )
    notes = relationship(
        "Rating",
        back_populates="repas",
        cascade="all, delete-orphan",
    )
