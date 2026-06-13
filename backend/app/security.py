"""
Utilitaires de sécurité : hachage des mots de passe et jetons JWT.

Deux responsabilités :
1. Mots de passe : on ne stocke JAMAIS le mot de passe en clair. On stocke son
   empreinte (hash) calculée avec bcrypt. bcrypt intègre un "sel" aléatoire et est
   volontairement lent, ce qui rend les attaques par force brute coûteuses.
2. JWT (JSON Web Token) : à la connexion, on émet un jeton signé avec une clé
   secrète. Le client le renvoie à chaque requête pour prouver son identité, sans
   que le serveur ait à stocker de session (authentification "stateless").
"""

from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.config import settings


# --- Mots de passe (bcrypt) ---

def hash_password(password: str) -> str:
    """Calcule l'empreinte bcrypt d'un mot de passe (avec sel aléatoire)."""
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Vérifie qu'un mot de passe en clair correspond à l'empreinte stockée."""
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )


# --- Jetons JWT ---

def create_access_token(subject: str) -> str:
    """Crée un jeton JWT signé.

    - "sub" (subject) : identifie l'utilisateur (ici, son id).
    - "exp" : date d'expiration au-delà de laquelle le jeton n'est plus valide.
    """
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> dict:
    """Vérifie la signature + l'expiration et renvoie le contenu (payload).

    Lève une exception jwt.* si le jeton est invalide ou expiré.
    """
    return jwt.decode(
        token,
        settings.jwt_secret_key,
        algorithms=[settings.jwt_algorithm],
    )
