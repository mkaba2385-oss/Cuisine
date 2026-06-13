"""
Connexion à la base de données via SQLAlchemy.

Ce module crée :
- l'engine (le moteur qui parle réellement à PostgreSQL),
- SessionLocal (une "fabrique" de sessions pour faire des requêtes),
- Base (la classe parente dont hériteront tous les futurs modèles/tables),
- get_db() (une dépendance FastAPI qui ouvre puis ferme une session par requête).

La configuration vient de app.config.settings, donc des variables d'environnement.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

# Le moteur de connexion. pool_pre_ping=True vérifie que la connexion est
# toujours vivante avant de l'utiliser (évite les erreurs sur connexions mortes).
engine = create_engine(settings.database_url, pool_pre_ping=True)

# Fabrique de sessions : chaque session représente une "conversation" avec la base.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe de base de l'ORM : les futurs modèles (User, Meal, ...) en hériteront.
Base = declarative_base()


def get_db():
    """Dépendance FastAPI : fournit une session DB et la referme toujours.

    Usage (étapes suivantes) : def route(db: Session = Depends(get_db)).
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
