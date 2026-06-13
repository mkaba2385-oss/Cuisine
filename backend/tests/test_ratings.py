"""Tests des notations et de la réputation."""

import pytest


@pytest.fixture
def repas_passe(client, make_user, meal_payload):
    """Prépare un repas PASSÉ avec : Alice (cuisinier), Bob et Carol (convives),
    et Dave (non-participant). Renvoie les acteurs + l'id du repas."""
    alice = make_user("Alice")
    bob = make_user("Bob")
    carol = make_user("Carol")
    dave = make_user("Dave")
    meal = client.post(
        "/meals",
        json=meal_payload(date_heure="2020-01-01T19:00:00Z", nombre_max_convives=4),
        headers=alice["headers"],
    ).json()
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    client.post(f"/meals/{meal['id']}/register", headers=carol["headers"])
    return {"meal_id": meal["id"], "alice": alice, "bob": bob, "carol": carol, "dave": dave}


# ----- Cas nominal -----

def test_convive_rates_cook(client, repas_passe):
    p = repas_passe
    r = client.post(
        f"/meals/{p['meal_id']}/ratings",
        json={"note_id": p["alice"]["id"], "valeur": 5, "commentaire": "Excellent !"},
        headers=p["bob"]["headers"],
    )
    assert r.status_code == 201
    assert r.json()["valeur"] == 5


def test_cook_rates_convive(client, repas_passe):
    p = repas_passe
    r = client.post(
        f"/meals/{p['meal_id']}/ratings",
        json={"note_id": p["bob"]["id"], "valeur": 4},
        headers=p["alice"]["headers"],
    )
    assert r.status_code == 201


def test_reputation_average(client, repas_passe):
    p = repas_passe
    # Bob note Alice 5, Carol note Alice 3 -> moyenne 4.0 sur 2 avis.
    client.post(f"/meals/{p['meal_id']}/ratings",
                json={"note_id": p["alice"]["id"], "valeur": 5}, headers=p["bob"]["headers"])
    client.post(f"/meals/{p['meal_id']}/ratings",
                json={"note_id": p["alice"]["id"], "valeur": 3}, headers=p["carol"]["headers"])
    rep = client.get(f"/users/{p['alice']['id']}/reputation", headers=p["bob"]["headers"]).json()
    assert rep["nombre_avis"] == 2
    assert rep["note_moyenne"] == 4.0


def test_reputation_no_reviews(client, make_user):
    alice = make_user("Alice")
    rep = client.get(f"/users/{alice['id']}/reputation", headers=alice["headers"]).json()
    assert rep["nombre_avis"] == 0
    assert rep["note_moyenne"] is None


def test_profile_includes_reviews_with_comment(client, repas_passe):
    p = repas_passe
    client.post(f"/meals/{p['meal_id']}/ratings",
                json={"note_id": p["alice"]["id"], "valeur": 5, "commentaire": "Top"},
                headers=p["bob"]["headers"])
    profile = client.get(f"/users/{p['alice']['id']}", headers=p["bob"]["headers"]).json()
    assert len(profile["avis_recus"]) == 1
    assert profile["avis_recus"][0]["commentaire"] == "Top"


# ----- Cas limites -----

def test_duplicate_rating_rejected(client, repas_passe):
    p = repas_passe
    body = {"note_id": p["alice"]["id"], "valeur": 5}
    assert client.post(f"/meals/{p['meal_id']}/ratings", json=body, headers=p["bob"]["headers"]).status_code == 201
    assert client.post(f"/meals/{p['meal_id']}/ratings", json=body, headers=p["bob"]["headers"]).status_code == 409


def test_convive_to_convive_rejected(client, repas_passe):
    p = repas_passe
    r = client.post(
        f"/meals/{p['meal_id']}/ratings",
        json={"note_id": p["carol"]["id"], "valeur": 5},
        headers=p["bob"]["headers"],
    )
    assert r.status_code == 400  # sens cuisinier<->convive uniquement


def test_nonparticipant_cannot_rate(client, repas_passe):
    p = repas_passe
    r = client.post(
        f"/meals/{p['meal_id']}/ratings",
        json={"note_id": p["alice"]["id"], "valeur": 1},
        headers=p["dave"]["headers"],
    )
    assert r.status_code == 403


def test_self_rating_rejected(client, repas_passe):
    p = repas_passe
    r = client.post(
        f"/meals/{p['meal_id']}/ratings",
        json={"note_id": p["alice"]["id"], "valeur": 5},
        headers=p["alice"]["headers"],
    )
    assert r.status_code == 400


def test_future_meal_cannot_be_rated(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = client.post("/meals", json=meal_payload(date_heure="2030-01-01T19:00:00Z"),
                       headers=alice["headers"]).json()
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    r = client.post(f"/meals/{meal['id']}/ratings",
                    json={"note_id": alice["id"], "valeur": 5}, headers=bob["headers"])
    assert r.status_code == 400  # le repas n'a pas encore eu lieu


def test_rating_value_out_of_range_rejected(client, repas_passe):
    p = repas_passe
    r = client.post(f"/meals/{p['meal_id']}/ratings",
                    json={"note_id": p["alice"]["id"], "valeur": 6}, headers=p["bob"]["headers"])
    assert r.status_code == 422  # validation Pydantic (1..5)
