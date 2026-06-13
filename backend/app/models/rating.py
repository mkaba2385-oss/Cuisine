"""
Modèle Rating — une note attribuée après un repas.

Une note relie DEUX utilisateurs dans le contexte d'un repas :
- le "noteur" (celui qui donne la note),
- le "noté" (celui qui la reçoit).
Comme il y a deux liens vers la même table users, on précise explicitement
quelle clé étrangère correspond à quelle relation (foreign_keys=...).
"""

from sqlalchemy import Column, Integer, Text, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    valeur = Column(Integer, nullable=False)
    commentaire = Column(Text, nullable=True)

    # Deux clés étrangères vers users : le noteur et le noté.
    noteur_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    note_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)

    # --- Relations ---
    # foreign_keys lève l'ambiguïté entre les deux liens vers users.
    noteur = relationship("User", foreign_keys=[noteur_id], back_populates="notes_donnees")
    note = relationship("User", foreign_keys=[note_id], back_populates="notes_recues")
    repas = relationship("Meal", back_populates="notes")

    __table_args__ = (
        # La note doit rester entre 1 et 5 (intégrité garantie par la base).
        CheckConstraint("valeur >= 1 AND valeur <= 5", name="ck_rating_valeur_1_5"),
        # Un seul avis par couple (noteur, noté, repas) : empêche les doublons.
        UniqueConstraint("noteur_id", "note_id", "repas_id", name="uq_rating_noteur_note_repas"),
    )
