"""
Schémas Pydantic pour les repas, les inscriptions et la répartition des coûts.

Rappels :
- un schéma définit la "forme" et la validation des données d'API ;
- on sépare les schémas d'entrée (création/màj) des schémas de sortie (lecture).
"""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, ConfigDict


# --- Repas : entrée ---

class MealCreate(BaseModel):
    """Données pour créer un repas (POST /meals)."""
    titre: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None
    date_heure: datetime
    latitude: float
    longitude: float
    prix_par_personne: float = Field(ge=0)        # >= 0
    nombre_max_convives: int = Field(ge=1)        # au moins 1 place
    allergenes: Optional[List[str]] = None
    regimes_compatibles: Optional[List[str]] = None


class MealUpdate(BaseModel):
    """Données pour modifier un repas (PUT /meals/{id}). Tous les champs optionnels :
    on ne met à jour que ceux qui sont fournis (mise à jour partielle)."""
    titre: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = None
    date_heure: Optional[datetime] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    prix_par_personne: Optional[float] = Field(default=None, ge=0)
    nombre_max_convives: Optional[int] = Field(default=None, ge=1)
    allergenes: Optional[List[str]] = None
    regimes_compatibles: Optional[List[str]] = None


# --- Repas : sortie ---

class MealRead(BaseModel):
    """Vue résumée d'un repas (utilisée dans la liste)."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    titre: str
    description: Optional[str] = None
    date_heure: datetime
    latitude: float
    longitude: float
    prix_par_personne: float
    nombre_max_convives: int
    allergenes: Optional[List[str]] = None
    regimes_compatibles: Optional[List[str]] = None
    cuisinier_id: int


class MealListItem(MealRead):
    """Repas dans la liste, enrichi du statut de l'utilisateur connecté.

    Permet d'afficher sur chaque carte : nombre d'inscrits, repas complet,
    et si l'utilisateur est le cuisinier ou déjà inscrit.
    """
    nombre_inscrits: int
    places_restantes: int
    complet: bool
    est_cuisinier: bool   # l'utilisateur connecté est le cuisinier de ce repas
    est_inscrit: bool     # l'utilisateur connecté est inscrit comme convive


class ConviveRead(BaseModel):
    """Vue publique minimale d'un convive (on n'expose pas l'email ici)."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str


class RegistrationRead(BaseModel):
    """Une inscription : le convive + son statut."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    statut: str
    convive: ConviveRead


class Repartition(BaseModel):
    """Résultat du calcul de répartition des coûts (aucun paiement réel)."""
    prix_par_personne: float
    nombre_inscrits: int
    places_restantes: int
    cout_total: float                 # prix_par_personne * nombre_inscrits
    contribution_par_convive: float   # ce que doit chaque convive


class MealDetail(MealRead):
    """Vue détaillée d'un repas : résumé + état des places + répartition + convives."""
    cuisinier: ConviveRead
    nombre_inscrits: int
    places_restantes: int
    complet: bool
    repartition: Repartition
    convives: List[ConviveRead]
