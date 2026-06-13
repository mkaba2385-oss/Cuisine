"""
Configuration et fixtures pytest pour les tests du backend.

Principe :
- les tests tournent contre une base PostgreSQL DÉDIÉE (« ..._test »), créée
  automatiquement, distincte de la base de développement ;
- le schéma est recréé à neuf AVANT chaque test et supprimé après → isolation
  totale (aucun test ne dépend d'un autre) ;
- on teste l'API « de bout en bout » via le TestClient de FastAPI.
"""

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.config import settings
from app.database import Base, get_db
import app.models  # noqa: F401  (enregistre toutes les tables sur Base.metadata)
from app.main import app


def _url(dbname: str) -> str:
    return (
        f"postgresql+psycopg2://{settings.postgres_user}:{settings.postgres_password}"
        f"@{settings.postgres_host}:{settings.postgres_port}/{dbname}"
    )


# Base de test = nom de la base de dev suffixé par "_test".
TEST_DB = f"{settings.postgres_db}_test"
engine = create_engine(_url(TEST_DB))
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


@pytest.fixture(scope="session", autouse=True)
def _create_test_database():
    """Crée la base de test si elle n'existe pas (via la base de maintenance 'postgres')."""
    admin = create_engine(_url("postgres"), isolation_level="AUTOCOMMIT")
    with admin.connect() as conn:
        exists = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :n"), {"n": TEST_DB}
        ).scalar()
        if not exists:
            conn.execute(text(f'CREATE DATABASE "{TEST_DB}"'))
    admin.dispose()
    yield


@pytest.fixture(autouse=True)
def _fresh_schema():
    """Recrée toutes les tables avant chaque test, les supprime après."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(autouse=True)
def _patch_chat_sessionlocal(monkeypatch):
    """Le chat WebSocket ouvre ses propres sessions (SessionLocal) :
    on les redirige vers la base de test."""
    import app.routers.chat as chat
    monkeypatch.setattr(chat, "SessionLocal", TestingSessionLocal)


@pytest.fixture
def db():
    """Session SQLAlchemy directe sur la base de test (pour les assertions en base)."""
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client():
    """Client de test FastAPI, avec get_db redirigé vers la base de test."""
    def _override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = _override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def make_user(client):
    """Fabrique un utilisateur (inscription + connexion) et renvoie ses infos + en-têtes.

    Usage : alice = make_user("Alice") ; client.get(..., headers=alice["headers"])
    """
    def _make(nom="Alice", email=None, password="password123", **extra):
        email = email or f"{nom.lower()}@test.fr"
        payload = {"nom": nom, "email": email, "password": password, **extra}
        client.post("/auth/register", json=payload)
        resp = client.post("/auth/login", json={"email": email, "password": password})
        token = resp.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        uid = client.get("/auth/me", headers=headers).json()["id"]
        return {"id": uid, "nom": nom, "email": email, "token": token, "headers": headers}

    return _make


@pytest.fixture
def meal_payload():
    """Renvoie une fonction qui fabrique le corps d'un repas (surchargeable)."""
    def _build(**over):
        base = {
            "titre": "Couscous royal",
            "description": "Fait maison",
            "date_heure": "2030-01-01T19:00:00Z",  # futur par défaut
            "latitude": 48.85,
            "longitude": 2.35,
            "prix_par_personne": 12.5,
            "nombre_max_convives": 2,
        }
        base.update(over)
        return base

    return _build
