"""Tests du cœur métier : repas (CRUD), inscriptions, répartition des coûts."""


def _create_meal(client, headers, meal_payload, **over):
    r = client.post("/meals", json=meal_payload(**over), headers=headers)
    assert r.status_code == 201
    return r.json()


# ----- Repas (CRUD) -----

def test_create_meal_sets_cook(client, make_user, meal_payload):
    alice = make_user("Alice")
    meal = _create_meal(client, alice["headers"], meal_payload)
    assert meal["cuisinier_id"] == alice["id"]


def test_list_requires_auth(client):
    assert client.get("/meals").status_code == 401


def test_list_exposes_user_status(client, make_user, meal_payload):
    alice = make_user("Alice")
    _create_meal(client, alice["headers"], meal_payload)
    items = client.get("/meals", headers=alice["headers"]).json()
    assert len(items) == 1
    assert items[0]["est_cuisinier"] is True
    assert items[0]["est_inscrit"] is False
    assert items[0]["nombre_inscrits"] == 0


def test_update_only_by_owner(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    # Bob (pas le cuisinier) ne peut pas modifier.
    assert client.put(f"/meals/{meal['id']}", json={"titre": "Pirate"}, headers=bob["headers"]).status_code == 403
    # Alice peut.
    r = client.put(f"/meals/{meal['id']}", json={"titre": "Couscous v2"}, headers=alice["headers"])
    assert r.status_code == 200
    assert r.json()["titre"] == "Couscous v2"


def test_delete_only_by_owner(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    assert client.delete(f"/meals/{meal['id']}", headers=bob["headers"]).status_code == 403
    assert client.delete(f"/meals/{meal['id']}", headers=alice["headers"]).status_code == 204
    assert client.get(f"/meals/{meal['id']}", headers=alice["headers"]).status_code == 404


def test_update_max_below_current_inscrits_rejected(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    carol = make_user("Carol")
    meal = _create_meal(client, alice["headers"], meal_payload, nombre_max_convives=2)
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    client.post(f"/meals/{meal['id']}/register", headers=carol["headers"])
    # 2 inscrits -> on ne peut pas redescendre le maximum à 1.
    r = client.put(f"/meals/{meal['id']}", json={"nombre_max_convives": 1}, headers=alice["headers"])
    assert r.status_code == 400


# ----- Répartition des coûts -----

def test_cost_split_in_detail(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload, prix_par_personne=12.5, nombre_max_convives=4)
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    detail = client.get(f"/meals/{meal['id']}", headers=alice["headers"]).json()
    rep = detail["repartition"]
    assert rep["nombre_inscrits"] == 1
    assert rep["contribution_par_convive"] == 12.5
    assert rep["cout_total"] == 12.5            # 12.5 * 1 inscrit
    assert detail["places_restantes"] == 3


# ----- Inscriptions -----

def test_register_ok(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    r = client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    assert r.status_code == 201
    assert r.json()["convive"]["id"] == bob["id"]


def test_register_full_rejected(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    carol = make_user("Carol")
    meal = _create_meal(client, alice["headers"], meal_payload, nombre_max_convives=1)
    assert client.post(f"/meals/{meal['id']}/register", headers=bob["headers"]).status_code == 201
    r = client.post(f"/meals/{meal['id']}/register", headers=carol["headers"])
    assert r.status_code == 409  # complet


def test_register_duplicate_rejected(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    r = client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    assert r.status_code == 409  # déjà inscrit


def test_cook_cannot_register_own_meal(client, make_user, meal_payload):
    alice = make_user("Alice")
    meal = _create_meal(client, alice["headers"], meal_payload)
    r = client.post(f"/meals/{meal['id']}/register", headers=alice["headers"])
    assert r.status_code == 400


def test_register_nonexistent_meal(client, make_user):
    bob = make_user("Bob")
    assert client.post("/meals/999999/register", headers=bob["headers"]).status_code == 404


def test_unregister_ok_and_frees_place(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    assert client.delete(f"/meals/{meal['id']}/register", headers=bob["headers"]).status_code == 204
    detail = client.get(f"/meals/{meal['id']}", headers=alice["headers"]).json()
    assert detail["nombre_inscrits"] == 0


def test_unregister_when_not_registered(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    assert client.delete(f"/meals/{meal['id']}/register", headers=bob["headers"]).status_code == 404


def test_list_registrations(client, make_user, meal_payload):
    alice = make_user("Alice")
    bob = make_user("Bob")
    meal = _create_meal(client, alice["headers"], meal_payload)
    client.post(f"/meals/{meal['id']}/register", headers=bob["headers"])
    regs = client.get(f"/meals/{meal['id']}/registrations", headers=alice["headers"]).json()
    assert [r["convive"]["nom"] for r in regs] == ["Bob"]
