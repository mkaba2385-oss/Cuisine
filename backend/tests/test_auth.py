"""Tests de l'authentification : inscription, connexion, route protégée."""

from app.models import User


# ----- Cas nominal -----

def test_register_returns_profile_without_hash(client):
    r = client.post("/auth/register", json={
        "nom": "Alice", "email": "alice@test.fr", "password": "password123",
    })
    assert r.status_code == 201
    data = r.json()
    assert data["nom"] == "Alice"
    assert data["email"] == "alice@test.fr"
    # Le hash du mot de passe ne doit JAMAIS être exposé.
    assert "hashed_password" not in data
    assert "password" not in data


def test_login_returns_jwt(client, make_user):
    make_user("Alice", email="alice@test.fr")
    r = client.post("/auth/login", json={"email": "alice@test.fr", "password": "password123"})
    assert r.status_code == 200
    body = r.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_me_returns_current_user(client, make_user):
    alice = make_user("Alice")
    r = client.get("/auth/me", headers=alice["headers"])
    assert r.status_code == 200
    assert r.json()["email"] == alice["email"]
    assert "hashed_password" not in r.json()


def test_password_is_hashed_in_db(client, db):
    client.post("/auth/register", json={
        "nom": "Bob", "email": "bob@test.fr", "password": "password123",
    })
    user = db.query(User).filter(User.email == "bob@test.fr").first()
    assert user is not None
    assert user.hashed_password != "password123"      # jamais en clair
    assert user.hashed_password.startswith("$2b$")     # signature bcrypt


# ----- Cas limites -----

def test_register_duplicate_email_rejected(client, make_user):
    make_user("Alice", email="alice@test.fr")
    r = client.post("/auth/register", json={
        "nom": "Autre", "email": "alice@test.fr", "password": "password123",
    })
    assert r.status_code == 400


def test_register_invalid_email_rejected(client):
    r = client.post("/auth/register", json={
        "nom": "X", "email": "pas-un-email", "password": "password123",
    })
    assert r.status_code == 422


def test_register_short_password_rejected(client):
    r = client.post("/auth/register", json={
        "nom": "X", "email": "x@test.fr", "password": "court",  # < 8 caractères
    })
    assert r.status_code == 422


def test_login_wrong_password_rejected(client, make_user):
    make_user("Alice", email="alice@test.fr")
    r = client.post("/auth/login", json={"email": "alice@test.fr", "password": "mauvais"})
    assert r.status_code == 401


def test_login_unknown_email_rejected(client):
    r = client.post("/auth/login", json={"email": "inconnu@test.fr", "password": "password123"})
    assert r.status_code == 401


def test_me_without_token_rejected(client):
    r = client.get("/auth/me")
    assert r.status_code == 401


def test_me_with_invalid_token_rejected(client):
    r = client.get("/auth/me", headers={"Authorization": "Bearer faux.token.invalide"})
    assert r.status_code == 401
