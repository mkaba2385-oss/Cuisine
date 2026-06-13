"""
Modèle User — un utilisateur de la plateforme (cuisinier et/ou convive).

Un même utilisateur peut, selon le contexte :
- proposer des repas (il est alors "cuisinier" du repas),
- s'inscrire à des repas (il est alors "convive"),
- écrire des messages, donner et recevoir des notes.
"""

from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    # email unique : empêche deux comptes avec la même adresse (intégrité).
    email = Column(String(255), unique=True, nullable=False, index=True)
    # Jamais le mot de passe en clair : on stockera son empreinte (hash bcrypt).
    hashed_password = Column(String(255), nullable=False)
    # Contraintes alimentaires de l'utilisateur (ex. ["végétarien", "sans gluten"]).
    # ARRAY = colonne tableau native de PostgreSQL (plusieurs valeurs par champ).
    contraintes_alimentaires = Column(ARRAY(String), nullable=True)
    # Position de l'utilisateur (pour la carte / proximité).
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)

    # --- Relations ---
    # Un User propose plusieurs Meals (côté "cuisinier").
    meals_cuisines = relationship(
        "Meal",
        back_populates="cuisinier",
        cascade="all, delete-orphan",
    )
    # Un User a plusieurs inscriptions (côté "convive").
    inscriptions = relationship(
        "Registration",
        back_populates="convive",
        cascade="all, delete-orphan",
    )
    # Un User écrit plusieurs messages de chat.
    messages = relationship(
        "Message",
        back_populates="auteur",
        cascade="all, delete-orphan",
    )
    # Notes données par cet utilisateur (il est le "noteur").
    notes_donnees = relationship(
        "Rating",
        foreign_keys="Rating.noteur_id",
        back_populates="noteur",
        cascade="all, delete-orphan",
    )
    # Notes reçues par cet utilisateur (il est le "noté").
    notes_recues = relationship(
        "Rating",
        foreign_keys="Rating.note_id",
        back_populates="note",
        cascade="all, delete-orphan",
    )
