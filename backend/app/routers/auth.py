"""
Routeur d'authentification : inscription, connexion, profil courant.

Routes :
- POST /auth/register : crée un compte (mot de passe haché via bcrypt).
- POST /auth/login    : vérifie les identifiants et renvoie un jeton JWT.
- GET  /auth/me       : route protégée, renvoie le profil de l'utilisateur connecté.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas.user import UserCreate, UserRead, LoginRequest, Token
from app.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentification"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    """Crée un nouvel utilisateur. Le mot de passe est haché, jamais stocké en clair."""
    # Unicité de l'email vérifiée côté application (en plus de la contrainte DB).
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un compte existe déjà avec cet email",
        )
    user = User(
        nom=payload.nom,
        email=payload.email,
        hashed_password=hash_password(payload.password),  # hachage bcrypt
        contraintes_alimentaires=payload.contraintes_alimentaires,
        latitude=payload.latitude,
        longitude=payload.longitude,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user  # converti en UserRead -> le hash n'est pas exposé


@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """Vérifie email + mot de passe et renvoie un jeton JWT si valides."""
    user = db.query(User).filter(User.email == payload.email).first()
    # Même message d'erreur que l'email existe ou non : on ne révèle pas
    # quels emails sont enregistrés (bonne pratique de sécurité).
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
        )
    access_token = create_access_token(subject=str(user.id))
    return Token(access_token=access_token)


@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    """Route protégée : ne répond qu'avec un jeton JWT valide."""
    return current_user
