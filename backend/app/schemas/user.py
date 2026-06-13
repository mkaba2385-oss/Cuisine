"""
Schémas Pydantic liés à l'utilisateur et à l'authentification.

Les schémas définissent la "forme" des données échangées avec l'API et assurent
leur VALIDATION automatique (types, email valide, longueurs...). Ils sont distincts
des modèles SQLAlchemy : un modèle = une table ; un schéma = un contrat d'API.
Important : on n'expose JAMAIS le mot de passe (ni son hash) en sortie.
"""

from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserCreate(BaseModel):
    """Données attendues pour l'inscription (POST /auth/register)."""
    nom: str = Field(min_length=1, max_length=100)
    email: EmailStr  # Validé comme une adresse email correcte.
    # 8 caractères min ; 72 max = limite technique de bcrypt (octets).
    password: str = Field(min_length=8, max_length=72)
    contraintes_alimentaires: Optional[List[str]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class UserRead(BaseModel):
    """Données renvoyées au client (jamais le mot de passe / hash)."""
    # from_attributes=True : permet de construire ce schéma à partir d'un objet
    # SQLAlchemy (lecture des attributs de l'objet User).
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    email: EmailStr
    contraintes_alimentaires: Optional[List[str]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class LoginRequest(BaseModel):
    """Identifiants attendus pour la connexion (POST /auth/login)."""
    email: EmailStr
    password: str


class Token(BaseModel):
    """Jeton renvoyé après une connexion réussie."""
    access_token: str
    token_type: str = "bearer"
