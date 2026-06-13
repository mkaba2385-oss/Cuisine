"""
Dépendances FastAPI réutilisables.

get_current_user() protège les routes : elle extrait le jeton JWT de l'en-tête
HTTP "Authorization: Bearer <token>", le valide, et renvoie l'utilisateur courant.
Toute route qui déclare `Depends(get_current_user)` devient ainsi protégée :
sans jeton valide, l'accès est refusé (401).
"""

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.security import decode_access_token

# Déclare le schéma de sécurité "Bearer token". tokenUrl sert à la doc Swagger
# (bouton "Authorize") ; concrètement, le jeton est lu dans l'en-tête Authorization.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """Valide le jeton JWT et renvoie l'utilisateur correspondant."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Jeton invalide ou expiré",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        # Signature invalide, jeton expiré, malformé... -> accès refusé.
        raise credentials_exception

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user
