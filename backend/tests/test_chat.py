"""Tests du chat : historique REST et WebSocket temps réel (accès participants)."""

import pytest
from starlette.websockets import WebSocketDisconnect


@pytest.fixture
def repas_chat(client, make_user, meal_payload):
    """Alice (cuisinier), Bob (convive inscrit), Carol (non-participant)."""
    alice = make_user("Alice")
    bob = make_user("Bob")
    carol = make_user("Carol")
    meal = client.post("/meals", json=meal_payload(), headers=alice["headers"]).json()
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    return {"meal_id": meal["id"], "alice": alice, "bob": bob, "carol": carol}


# ----- Historique REST -----

def test_history_empty_for_participant(client, repas_chat):
    p = repas_chat
    r = client.get(f"/meals/{p['meal_id']}/messages", headers=p["bob"]["headers"])
    assert r.status_code == 200
    assert r.json() == []


def test_history_forbidden_for_nonparticipant(client, repas_chat):
    p = repas_chat
    r = client.get(f"/meals/{p['meal_id']}/messages", headers=p["carol"]["headers"])
    assert r.status_code == 403


# ----- WebSocket temps réel -----

def test_ws_send_receive_and_persist(client, repas_chat):
    p = repas_chat
    mid, bob = p["meal_id"], p["bob"]
    url = f"/ws/meals/{mid}/chat?token={bob['token']}"
    with client.websocket_connect(url) as ws:
        ws.send_json({"contenu": "Bonjour à tous !"})
        recu = ws.receive_json()                 # diffusion renvoyée à l'émetteur
        assert recu["contenu"] == "Bonjour à tous !"
        assert recu["auteur"]["id"] == bob["id"]

    # Le message a été persisté : on le retrouve dans l'historique REST.
    history = client.get(f"/meals/{mid}/messages", headers=bob["headers"]).json()
    assert len(history) == 1
    assert history[0]["contenu"] == "Bonjour à tous !"


def test_ws_nonparticipant_rejected(client, repas_chat):
    p = repas_chat
    url = f"/ws/meals/{p['meal_id']}/chat?token={p['carol']['token']}"
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect(url) as ws:
            ws.receive_json()


def test_ws_invalid_token_rejected(client, repas_chat):
    p = repas_chat
    url = f"/ws/meals/{p['meal_id']}/chat?token=jeton_invalide"
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect(url) as ws:
            ws.receive_json()
