## Module 13 — Les tests automatisés (pytest) et les données de démo (seed)

Notre application « CuisineEnsemble » grandit : inscription, repas, notes, chat… À chaque nouvelle fonctionnalité, il y a un risque de **casser sans le vouloir** quelque chose qui marchait avant. Comment être sûr que tout fonctionne encore, sans tester à la main les dizaines de scénarios à chaque modification ? La réponse tient en deux outils : les **tests automatisés** (pour vérifier le comportement) et le **seed** (pour remplir la base de données de démo). Ce module présente les deux.

### Pourquoi tester automatiquement

> 💡 **Concept**
> Un **test automatisé** est un petit programme qui **vérifie tout seul** qu'une partie de l'application se comporte comme prévu. On le relance autant de fois qu'on veut, en une seconde.

**Analogie.** C'est comme la check-list d'un pilote avant le décollage. Plutôt que de se fier à sa mémoire (« est-ce que j'ai bien tout vérifié ? »), on déroule une liste qui ne ment pas et n'oublie rien.

**Pourquoi c'est précieux.**
- **Non-régression** : on s'assure qu'une nouvelle modification n'a pas **cassé** (« fait régresser ») ce qui marchait. C'est le bénéfice n°1.
- **Confiance** : on peut modifier le code sereinement. Si les tests passent toujours, on n'a rien cassé.

> ✅ **À retenir**
> Tester à la main, c'est lent et on oublie des cas. Tester automatiquement, c'est rapide, fiable et reproductible. C'est ce qui permet de modifier le code **sans peur**.

### Une base de test DÉDIÉE et isolée

On ne teste **jamais** sur la vraie base : on risquerait d'effacer ou de polluer les données réelles. On utilise une **base séparée**, dédiée aux tests.

```python
TEST_DB = f"{settings.postgres_db}_test"
```

> 💡 **Concept**
> Le suffixe **`_test`** sépare clairement la base de test de la vraie. Si la base de prod s'appelle `cuisine`, la base de test s'appelle `cuisine_test`. Aucun risque de confusion.

#### L'isolation : repartir de zéro à chaque test

> 💡 **Concept**
> L'**isolation** signifie qu'un test ne doit **jamais** dépendre d'un autre. Chaque test démarre dans un état propre et prévisible.

**Analogie.** C'est comme une cuisine de restaurant : on nettoie le plan de travail **avant chaque plat**. Sinon, les restes du plat précédent gâcheraient le suivant.

```python
@pytest.fixture(autouse=True)
def _fresh_schema():
    Base.metadata.create_all(bind=engine)   # AVANT le test : on crée toutes les tables
    yield                                    # ici, le test s'exécute
    Base.metadata.drop_all(bind=engine)     # APRÈS le test : on supprime tout
```

Avant chaque test, `create_all` reconstruit un schéma tout neuf et vide. Après le test, `drop_all` efface tout. Le test suivant repart donc d'une base parfaitement propre. Le `yield` marque le moment exact où le test s'exécute : ce qui est **avant** sert de préparation, ce qui est **après** sert de nettoyage.

> 💡 **Concept**
> `autouse=True` veut dire que cette fixture s'applique **automatiquement** à tous les tests, sans qu'on ait à la demander. La remise à zéro est garantie partout.

### Les fixtures pytest : des outils réutilisables

> 💡 **Concept**
> Une **fixture** est un outil **réutilisable** préparé à l'avance pour les tests : une base propre, un faux navigateur, un utilisateur déjà créé… On le « demande » et pytest le fournit.

**Analogie.** Une fixture, c'est la mise en place du cuisinier (la *mise en place*) : les ingrédients épluchés et les ustensiles prêts **avant** de cuisiner. On ne refait pas la préparation à chaque plat.

#### Le client : un faux navigateur

```python
@pytest.fixture
def client():
    def _override_get_db():
        session = TestingSessionLocal()     # une session vers la base de TEST
        try: yield session
        finally: session.close()
    app.dependency_overrides[get_db] = _override_get_db   # on remplace get_db
    with TestClient(app) as test_client: yield test_client
    app.dependency_overrides.clear()        # on nettoie après
```

> 💡 **Concept**
> `TestClient` est un **faux navigateur** : il envoie de vraies requêtes (`/auth/register`, `/auth/login`…) à l'application, mais **sans réseau ni serveur web**. Tout se passe en mémoire, donc très vite.

> 💡 **Concept**
> `dependency_overrides` permet de **remplacer une dépendance** le temps des tests. Ici, on remplace `get_db` (qui pointe vers la vraie base) par `_override_get_db` (qui pointe vers la base de **test**). L'application ne s'en rend même pas compte.

C'est l'astuce centrale : on garde le code de l'application **exactement tel quel**, mais on lui glisse en douce la base de test à la place de la vraie. À la fin, `clear()` rétablit tout.

#### make_user : créer un utilisateur prêt à l'emploi

```python
@pytest.fixture
def make_user(client):
    def _make(nom="Alice", email=None, password="password123", **extra):
        email = email or f"{nom.lower()}@test.fr"
        client.post("/auth/register", json={"nom": nom, "email": email, "password": password, **extra})
        resp = client.post("/auth/login", json={"email": email, "password": password})
        token = resp.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        uid = client.get("/auth/me", headers=headers).json()["id"]
        return {"id": uid, "nom": nom, "email": email, "token": token, "headers": headers}
    return _make
```

Cette fixture **fabrique un utilisateur complet** en une ligne dans les tests. Elle enchaîne trois vraies requêtes : inscription (`/auth/register`), connexion (`/auth/login`) pour récupérer le **jeton**, puis `/auth/me` pour récupérer l'**id**. Elle renvoie un dictionnaire pratique avec l'id, le nom, l'email, le jeton et les `headers` tout prêts pour les requêtes suivantes.

> ✅ **À retenir**
> Grâce à `make_user`, un test n'a pas à réécrire à chaque fois la création d'un compte. Il demande la fixture, appelle `make_user("Bob")`, et reçoit un utilisateur connecté prêt à agir.

### Le test « de bout en bout »

> 💡 **Concept**
> Un test **de bout en bout** (*end-to-end*) vérifie un scénario **complet**, comme le ferait un vrai utilisateur : il passe par les vraies routes HTTP, de l'inscription jusqu'au résultat final.

Comme `make_user` fait de vraies requêtes via `TestClient`, et que `TestClient` traverse toute l'application jusqu'à la base de test, nos tests vérifient la chaîne entière : route → logique → base de données. Ce n'est pas juste un bout de code isolé, c'est le **comportement réel** de l'application.

### Les fichiers de tests du projet

Le projet regroupe ses tests par thème :
- **test_auth** : inscription, connexion, jeton, profil.
- **test_meals** : création de repas, inscription/désinscription, listes.
- **test_ratings** : ajout de notes, et l'unicité (impossible de noter deux fois).
- **test_chat** : historique des messages et accès réservé aux participants.

Chaque fichier couvre les **cas nominaux** (« tout se passe bien ») **et** les **cas limites** (« l'utilisateur n'est pas connecté », « le repas n'existe pas », « on note deux fois »…). Quand on lance la suite, on obtient un résumé du type :

```text
42 passed
```

> ✅ **À retenir**
> « 42 passed » signifie que les 42 tests ont réussi : tous les comportements vérifiés sont conformes. Si un seul échouait, pytest l'indiquerait précisément (quel test, quelle ligne, quelle valeur attendue).

### seed.py : remplir la base de démo

Tester, c'est bien. Mais pour **utiliser** l'application à la main (en développement, en démo), il faut des données : des comptes, des repas, des messages. Les saisir un par un est fastidieux. Le script `seed.py` le fait pour nous.

> 💡 **Concept**
> **« Seed »** signifie « semence » : un script qui **ensemence** la base avec un jeu de données réaliste, en une seule commande.

`seed.py` **remet d'abord la base à zéro**, puis la remplit avec :
- des **utilisateurs** : Alice, Bob, Carla, David, Emma, Farid (tous avec le même mot de passe : `password123`) ;
- des **repas passés et futurs** ;
- des **inscriptions** à ces repas ;
- des **messages** dans les chats.

On obtient ainsi une application « vivante » immédiatement, sans avoir à tout saisir. La commande, dans l'environnement Docker, est :

```bash
docker compose exec backend python seed.py
```

> ⚠️ **Piège courant**
> `seed.py` **EFFACE les données existantes** avant de remplir la base ! Il **remet à zéro**. Ne le lance **jamais** sur une base contenant de vraies données à conserver. C'est un outil de **développement et de démo**, pas de production.

### ✅ Ce qu'il faut retenir

- Les **tests automatisés** donnent la **non-régression** et la **confiance** : on modifie sans peur.
- On utilise une **base de test dédiée** (suffixe **`_test`**), jamais la vraie.
- L'**isolation** recrée le schéma **avant** chaque test (`create_all`) et le supprime **après** (`drop_all`), via une fixture `autouse=True`.
- Une **fixture** est un outil réutilisable préparé d'avance (base propre, client, utilisateur).
- **`TestClient`** est un faux navigateur ; **`dependency_overrides`** remplace `get_db` par la base de test.
- `make_user` fabrique un utilisateur connecté en une ligne ; les tests sont **de bout en bout**.
- Les fichiers **test_auth / test_meals / test_ratings / test_chat** couvrent cas nominaux **et** limites ; « **42 passed** » = tout réussit.
- **`seed.py`** remet à zéro puis remplit la base de démo (Alice, Bob… mot de passe `password123`) ; il **efface** les données existantes.

### 📝 Exercices de révision

> 📝 **Exercice**
> Avec tes mots, explique ce qu'est la « non-régression » et pourquoi c'est la raison principale d'écrire des tests.

> 📝 **Exercice**
> Pourquoi recrée-t-on le schéma **avant chaque** test au lieu de le faire une seule fois au début de toute la suite ? Quel problème l'isolation évite-t-elle ?

> 📝 **Exercice**
> Explique le rôle de `dependency_overrides[get_db]`. Que se passerait-il, selon toi, si on l'oubliait et que les tests utilisaient la vraie base ?

> 📝 **Exercice**
> Un collègue veut remplir sa base locale avec des données de démo, mais il a déjà saisi à la main des repas importants. Que lui réponds-tu avant qu'il lance `seed.py` ?
