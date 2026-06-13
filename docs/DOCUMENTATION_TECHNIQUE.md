# Documentation technique — CuisineEnsemble

> Document de suivi du développement, rédigé **étape par étape**.
> Objectif : permettre de comprendre et d'**expliquer en soutenance** chaque
> composant créé et chaque technologie utilisée.

---

## Étape 1 — Squelette du projet (backend + base + Docker)

### 1.0 Objectif de l'étape

Poser des fondations propres et démarrables :

- un **backend FastAPI** qui répond sur une route de test `GET /health` ;
- une **base PostgreSQL** ;
- la **connexion à la base via SQLAlchemy**, configurée uniquement par
  variables d'environnement (aucun secret en dur) ;
- **Alembic** prêt pour les futures migrations de schéma ;
- un **docker-compose** qui lance backend + base ensemble ;
- un **`.env.example`** documentant la configuration et un **`.gitignore`** Python.

À ce stade, il n'y a volontairement **aucune table métier ni logique applicative** :
c'est uniquement le « châssis » du projet.

---

### 1.1 Arborescence créée

```
cuisine/
├── docker-compose.yml          # Orchestration : lance backend + PostgreSQL ensemble
├── .env.example                # Modèle de configuration (documenté, versionné)
├── .env                        # Configuration réelle (secrets, NON versionné)
├── .gitignore                  # Fichiers ignorés par Git (Python/Docker)
├── docs/
│   └── DOCUMENTATION_TECHNIQUE.md   # Ce document
└── backend/
    ├── Dockerfile              # Recette de construction de l'image du backend
    ├── .dockerignore           # Fichiers exclus de l'image Docker
    ├── requirements.txt        # Dépendances Python (versions épinglées)
    ├── alembic.ini             # Configuration de l'outil de migrations Alembic
    ├── alembic/
    │   ├── env.py              # Branche Alembic sur notre config + nos modèles
    │   ├── script.py.mako      # Gabarit des fichiers de migration générés
    │   └── versions/          # (vide) accueillera les migrations
    └── app/
        ├── __init__.py         # Marque "app" comme package Python
        ├── config.py           # Configuration via variables d'environnement
        ├── database.py         # Connexion SQLAlchemy (engine, session, Base)
        └── main.py             # Application FastAPI + route GET /health
```

**Pourquoi cette organisation ?**
Le code applicatif est isolé dans `backend/app/` (séparation claire entre code,
configuration de migrations et orchestration). C'est une structure standard et
extensible : aux étapes suivantes on ajoutera `app/models/`, `app/routers/`, etc.,
sans rien réorganiser.

---

### 1.2 Description de chaque composant

#### `backend/app/main.py` — Point d'entrée de l'API
Crée l'objet `app = FastAPI(...)` (l'application web) et déclare la route de test
`GET /health` qui renvoie `{"status": "ok"}`. Cette route sert de **« preuve de
vie »** : si elle répond, c'est que le serveur démarre et fonctionne. Elle sera
aussi réutilisable plus tard par Docker ou un outil de monitoring.

#### `backend/app/config.py` — Configuration centralisée
Utilise **pydantic-settings** pour lire la configuration depuis les **variables
d'environnement** (`POSTGRES_USER`, `POSTGRES_PASSWORD`, etc.). Aucun identifiant
n'est écrit en dur dans le code. La propriété `database_url` reconstruit l'URL de
connexion SQLAlchemy à partir de ces variables. Point clé de sécurité et de
portabilité : on peut changer de mot de passe ou de serveur **sans toucher au code**.

#### `backend/app/database.py` — Connexion à la base
Met en place les briques SQLAlchemy :
- **`engine`** : le moteur qui dialogue réellement avec PostgreSQL ;
- **`SessionLocal`** : une fabrique de **sessions** (une session = une
  « conversation » transactionnelle avec la base) ;
- **`Base`** : la classe parente dont **hériteront tous les futurs modèles**
  (tables) ;
- **`get_db()`** : une dépendance FastAPI qui ouvre une session pour chaque
  requête et la **referme toujours** ensuite (évite les fuites de connexions).

#### `backend/requirements.txt` — Dépendances Python
Liste les bibliothèques nécessaires, avec **versions épinglées** pour une
installation **reproductible** (même résultat sur n'importe quelle machine).

#### `backend/Dockerfile` — Image du backend
Recette pour construire l'image du backend : part de `python:3.12-slim`, installe
les dépendances, copie le code, puis lance **Uvicorn** (le serveur qui exécute
FastAPI). L'installation des dépendances est faite **avant** la copie du code pour
profiter du **cache Docker** (builds plus rapides).

#### `backend/alembic.ini` + `backend/alembic/env.py` — Migrations
**Alembic** versionne l'évolution du **schéma** de la base (création de tables,
ajout de colonnes…) de façon contrôlée et réversible. Particularité de notre
configuration : l'URL de la base n'est **pas écrite dans `alembic.ini`** ; elle est
injectée dans `env.py` depuis nos variables d'environnement — **une seule source de
vérité** pour la configuration. `env.py` référence aussi `Base.metadata`, ce qui
permettra plus tard de **générer automatiquement** les migrations à partir des
modèles. La directive `prepend_sys_path = .` d'`alembic.ini` ajoute le dossier de
travail au chemin Python pour qu'`env.py` puisse importer le package `app`.

#### `docker-compose.yml` — Orchestration
Décrit deux **services** :
- **`db`** : PostgreSQL, avec un **volume** pour persister les données et un
  **healthcheck** (test de disponibilité) ;
- **`backend`** : construit depuis le Dockerfile, démarre **seulement quand la base
  est prête** (`depends_on: condition: service_healthy`), et monte le code local
  pour le **rechargement à chaud** en développement.

Bénéfice : **une seule commande** lance tout l'environnement, à l'identique sur
n'importe quelle machine (« ça marche chez moi » résolu).

#### `.env.example` / `.env` — Configuration d'environnement
`.env.example` est le **modèle documenté** (versionné) ; `.env` est la
configuration **réelle** (avec les secrets), **non versionnée**. On démarre un
nouvel environnement en copiant l'un vers l'autre.

#### `.gitignore` — Fichiers ignorés par Git
Empêche de versionner les secrets (`.env`), les caches Python (`__pycache__/`), les
environnements virtuels, etc. Évite les fuites de secrets et garde le dépôt propre.

---

### 1.3 Technologies utilisées (rappel express pour la soutenance)

| Technologie | Rôle dans cette étape |
|---|---|
| **FastAPI** | Framework qui expose l'API ; génère une doc interactive (Swagger). |
| **Uvicorn** | Serveur ASGI qui exécute l'application FastAPI. |
| **PostgreSQL** | Base de données relationnelle qui stockera les données. |
| **SQLAlchemy** | ORM : manipuler la base avec des objets Python plutôt que du SQL brut. |
| **Alembic** | Migrations : faire évoluer le schéma de la base de façon versionnée. |
| **pydantic-settings** | Charge et valide la configuration depuis l'environnement. |
| **psycopg2** | Pilote qui permet à Python de parler à PostgreSQL. |
| **Docker / docker-compose** | Empaqueter et lancer backend + base ensemble, à l'identique partout. |

---

### 1.4 Démarrer et tester

> Prérequis : **Docker** et **Docker Compose** installés.

**1) Préparer la configuration** (si le `.env` n'existe pas déjà) :
```bash
cd cuisine
cp .env.example .env
```

**2) Construire et lancer** backend + base :
```bash
docker compose up --build
```
Attendre les lignes indiquant que PostgreSQL est prêt puis qu'Uvicorn écoute sur
`http://0.0.0.0:8000`.

**3) Tester la route `GET /health`** (dans un autre terminal) :
```bash
curl http://localhost:8000/health
```
Résultat attendu :
```json
{"status":"ok"}
```

**4) Vérifier la documentation interactive** (générée automatiquement par FastAPI),
en ouvrant dans le navigateur :
```
http://localhost:8000/docs
```

**5) Arrêter l'environnement :**
```bash
docker compose down            # arrête et supprime les conteneurs
docker compose down -v         # idem + supprime aussi les données de la base
```

---

### 1.5 Ce qui n'est volontairement PAS fait à cette étape

Conformément à la méthode « une étape à la fois » : pas de modèles de données, pas
d'authentification, pas de CRUD, pas de frontend. Ce sera l'objet des étapes
suivantes, construites sur ce squelette.

---

## Étape 2 — Modèle de données (modèles SQLAlchemy + migration)

### 2.0 Objectif de l'étape

Traduire le modèle de données du cadrage en **modèles SQLAlchemy** (classes Python
= tables SQL), définir correctement leurs **relations**, puis créer et appliquer
une **migration Alembic** pour matérialiser ces tables dans PostgreSQL.

### 2.1 Organisation des fichiers

On crée un **package** `backend/app/models/` avec un fichier par entité :

```
backend/app/models/
├── __init__.py        # importe tous les modèles (les enregistre sur Base.metadata)
├── user.py            # User
├── meal.py            # Meal
├── registration.py    # Registration (table d'association User <-> Meal)
├── message.py         # Message
└── rating.py          # Rating
```

**Pourquoi un package plutôt qu'un seul fichier ?** Chaque entité est isolée et
lisible ; on ajoutera facilement d'autres modèles plus tard. Le fichier
`__init__.py` ré-exporte tout : il suffit d'`import app.models` pour qu'Alembic
« voie » toutes les tables (ligne ajoutée dans `alembic/env.py`).

### 2.2 Les 5 entités et leurs champs

| Entité | Champs principaux | Rôle |
|---|---|---|
| **User** | `id`, `nom`, `email` (unique), `hashed_password`, `contraintes_alimentaires`, `latitude`, `longitude` | Un utilisateur (cuisinier et/ou convive). |
| **Meal** | `id`, `titre`, `description`, `date_heure`, `latitude`, `longitude`, `prix_par_personne`, `nombre_max_convives`, `allergenes`, `regimes_compatibles`, `cuisinier_id` (FK→User) | Un repas proposé par un cuisinier. |
| **Registration** | `id`, `convive_id` (FK→User), `repas_id` (FK→Meal), `statut` | Inscription d'un convive à un repas (table d'association). |
| **Message** | `id`, `contenu`, `horodatage`, `auteur_id` (FK→User), `repas_id` (FK→Meal) | Message du chat de groupe d'un repas. |
| **Rating** | `id`, `valeur`, `commentaire`, `noteur_id` (FK→User), `note_id` (FK→User), `repas_id` (FK→Meal) | Note d'un utilisateur par un autre, après un repas. |

### 2.3 Les relations (le cœur de l'étape)

- Un **User** propose plusieurs **Meals** → `User.meals_cuisines` ⇄ `Meal.cuisinier`.
- Un **Meal** a plusieurs **Registrations** → `Meal.inscriptions` ⇄ `Registration.repas`.
- Un **User** a plusieurs **Registrations** → `User.inscriptions` ⇄ `Registration.convive`.
- Un **Meal** a plusieurs **Messages** → `Meal.messages` ⇄ `Message.repas`.
- Un **User** écrit plusieurs **Messages** → `User.messages` ⇄ `Message.auteur`.
- Un **Rating** relie **deux Users** (noteur / noté) dans le contexte d'un **Meal**.

`back_populates` rend chaque relation **bidirectionnelle** (on peut naviguer dans
les deux sens : `repas.cuisinier` et `cuisinier.meals_cuisines`).

### 2.4 Choix techniques importants (à savoir expliquer)

- **`ARRAY(String)` (PostgreSQL)** pour `contraintes_alimentaires`, `allergenes`,
  `regimes_compatibles` : un champ peut contenir **plusieurs valeurs** (colonne
  tableau native de PostgreSQL), plutôt qu'un texte à parser à la main.
- **`Numeric(10, 2)`** pour le prix : type **décimal exact** adapté à de l'argent
  (les `float` introduiraient des erreurs d'arrondi).
- **`DateTime(timezone=True)`** : on stocke les dates **avec fuseau horaire**.
- **`UniqueConstraint(convive_id, repas_id)`** sur Registration : un convive ne
  peut **pas s'inscrire deux fois** au même repas (intégrité garantie par la base).
- **`CheckConstraint(valeur entre 1 et 5)`** sur Rating : une note **hors plage est
  rejetée** par la base, pas seulement par le code.
- **`foreign_keys=...`** sur Rating : comme il y a **deux** clés étrangères vers
  `users` (noteur et noté), on précise explicitement laquelle correspond à quelle
  relation, sinon SQLAlchemy ne peut pas deviner.
- **`cascade="all, delete-orphan"`** : supprimer un parent (ex. un repas) supprime
  automatiquement ses enfants liés (inscriptions, messages, notes) côté ORM.
- **`server_default=func.now()`** sur `Message.horodatage` : la **base** met l'heure
  automatiquement à l'insertion.

### 2.5 Migration Alembic — comment elle a été créée

```bash
# 1) Générer automatiquement la migration à partir des modèles
docker compose exec backend alembic revision --autogenerate \
  -m "creation des tables initiales (users, meals, registrations, messages, ratings)"

# 2) Appliquer la migration à la base
docker compose exec backend alembic upgrade head
```

L'**autogénération** compare l'état des modèles Python avec l'état réel de la base,
et écrit le fichier de migration correspondant dans `backend/alembic/versions/`.
> Bonne pratique : **toujours relire** le fichier généré avant de l'appliquer.

### 2.6 Vérifier que les tables sont bien créées

```bash
# Lister les tables
docker compose exec db psql -U cuisine -d cuisine_ensemble -c "\dt"

# Voir le détail d'une table (colonnes, index, clés étrangères, contraintes)
docker compose exec db psql -U cuisine -d cuisine_ensemble -c "\d meals"
docker compose exec db psql -U cuisine -d cuisine_ensemble -c "\d ratings"

# Voir quelle migration est appliquée
docker compose exec db psql -U cuisine -d cuisine_ensemble -c "SELECT * FROM alembic_version;"
```

**Résultat constaté lors de la validation :**
- 5 tables métier créées (`users`, `meals`, `registrations`, `messages`, `ratings`)
  + la table technique `alembic_version`.
- `meals` : `prix_par_personne` en `numeric(10,2)`, colonnes `character varying[]`
  (les tableaux), FK `cuisinier_id → users(id)`, et est référencée par messages /
  ratings / registrations.
- `ratings` : `CHECK (valeur >= 1 AND valeur <= 5)` + 3 clés étrangères
  (noteur→users, noté→users, repas→meals).
- Un test ORM (création cuisinier + repas + inscription puis lecture via les
  relations) confirme que les relations **bidirectionnelles** fonctionnent.

### 2.7 Annuler / rejouer une migration (utile à connaître)

```bash
docker compose exec backend alembic downgrade -1   # revenir une étape en arrière
docker compose exec backend alembic upgrade head   # re-appliquer jusqu'à la dernière
docker compose exec backend alembic history        # historique des migrations
```

---

## Étape 3 — Authentification (inscription, connexion JWT, route protégée)

### 3.0 Objectif de l'étape

Permettre à un utilisateur de **créer un compte**, de **se connecter** et
d'accéder à des **routes protégées**, le tout de façon sécurisée :
- mot de passe **haché** (bcrypt), jamais stocké en clair ;
- authentification **sans session** (stateless) grâce à un **jeton JWT** ;
- une **dépendance** FastAPI qui protège n'importe quelle route.

### 3.1 Fichiers créés / modifiés

```
backend/app/
├── security.py              # (nouveau) hachage bcrypt + création/lecture JWT
├── dependencies.py          # (nouveau) get_current_user : protège les routes
├── schemas/
│   ├── __init__.py          # (nouveau)
│   └── user.py              # (nouveau) schémas Pydantic (UserCreate, Token, ...)
├── routers/
│   ├── __init__.py          # (nouveau)
│   └── auth.py              # (nouveau) routes /auth/register, /login, /me
├── config.py                # (modifié) ajout des paramètres JWT
└── main.py                  # (modifié) enregistre le routeur auth
```

Variables d'environnement ajoutées (`.env` / `.env.example` / `docker-compose.yml`) :
`JWT_SECRET_KEY`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`.

### 3.2 Notions clés (à savoir expliquer)

- **Hachage bcrypt** : on ne stocke jamais le mot de passe, mais une **empreinte**
  irréversible. bcrypt ajoute un **sel** aléatoire (deux mots de passe identiques
  donnent des hash différents) et est **volontairement lent** (résiste à la force
  brute). En base, le hash commence par `$2b$` — vérifié lors de la validation.
- **JWT (JSON Web Token)** : à la connexion, le serveur émet un **jeton signé** avec
  la `JWT_SECRET_KEY`. Le client le renvoie dans l'en-tête
  `Authorization: Bearer <token>`. Le serveur **vérifie la signature** et
  l'**expiration** sans stocker de session → authentification **stateless**,
  idéale pour une API + SPA React.
- **Pydantic** : valide automatiquement les données entrantes (email correct,
  longueur du mot de passe...). Une donnée invalide est rejetée avec un code **422**
  avant même d'atteindre la logique métier.
- **Schéma ≠ modèle** : `UserRead` (schéma de sortie) **n'expose jamais** le hash du
  mot de passe, alors que le modèle `User` (table) le contient.
- **Dépendance `get_current_user`** : injectée via `Depends(...)`, elle lit et
  valide le jeton ; toute route qui la déclare devient **protégée**.

### 3.3 Les routes

| Méthode | Route | Protégée ? | Rôle |
|---|---|---|---|
| POST | `/auth/register` | non | Crée un compte (mot de passe haché). Renvoie le profil (201). |
| POST | `/auth/login` | non | Vérifie les identifiants, renvoie un **jeton JWT**. |
| GET | `/auth/me` | **oui** | Renvoie le profil de l'utilisateur connecté. |

### 3.4 Tester le flux complet

> L'API tourne (`docker compose up -d`). Doc interactive : `http://localhost:8000/docs`.

```bash
BASE=http://localhost:8000

# 1) Inscription
curl -X POST $BASE/auth/register -H "Content-Type: application/json" \
  -d '{"nom":"Alice","email":"alice@cuisine.fr","password":"motdepasse123","contraintes_alimentaires":["végétarien"]}'

# 2) Connexion -> récupérer le token
TOKEN=$(curl -s -X POST $BASE/auth/login -H "Content-Type: application/json" \
  -d '{"email":"alice@cuisine.fr","password":"motdepasse123"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

# 3) Accès à la route protégée avec le token
curl $BASE/auth/me -H "Authorization: Bearer $TOKEN"
```

### 3.5 Résultats constatés lors de la validation

| Cas testé | Résultat attendu | Obtenu |
|---|---|---|
| Inscription valide | 201 + profil (sans hash) | ✅ |
| Connexion valide | 200 + jeton JWT | ✅ |
| `/auth/me` avec token valide | 200 + profil | ✅ |
| `/auth/me` **sans** token | 401 refusé | ✅ |
| `/auth/me` avec token bidon | 401 refusé | ✅ |
| Inscription email déjà pris | 400 refusé | ✅ |
| Connexion mauvais mot de passe | 401 refusé | ✅ |
| Inscription email invalide | 422 (validation Pydantic) | ✅ |
| Mot de passe en base | hash bcrypt `$2b$...`, jamais en clair | ✅ |

### 3.6 Point de sécurité

La connexion renvoie le **même message** que l'email existe ou non
(« Email ou mot de passe incorrect ») : on ne révèle pas quels emails sont
enregistrés. La `JWT_SECRET_KEY` est générée aléatoirement (`openssl rand -hex 32`)
et reste dans le `.env` **non versionné**.

---

## Étape 4 — Cœur métier (repas, inscriptions, répartition des coûts)

### 4.0 Objectif de l'étape

Implémenter les routes REST **protégées par JWT** du cœur de l'application :
gestion des repas (CRUD), inscriptions des convives (avec cas limites) et calcul
de la **répartition des coûts** (sans paiement réel).

### 4.1 Fichiers créés / modifiés

```
backend/app/
├── schemas/meal.py          # (nouveau) schémas repas, inscription, répartition
├── routers/meals.py         # (nouveau) routes repas + inscriptions + calcul
└── main.py                  # (modifié) enregistre le routeur meals
```

### 4.2 Les routes (toutes protégées par JWT)

| Méthode | Route | Rôle | Réservé au cuisinier ? |
|---|---|---|---|
| POST | `/meals` | Créer un repas (l'auteur devient cuisinier) | — |
| GET | `/meals` | Lister les repas | — |
| GET | `/meals/{id}` | Détail + **répartition** + convives | — |
| PUT | `/meals/{id}` | Modifier un repas | **oui** (sinon 403) |
| DELETE | `/meals/{id}` | Supprimer un repas | **oui** (sinon 403) |
| POST | `/meals/{id}/register` | S'inscrire comme convive | — |
| DELETE | `/meals/{id}/register` | Se désinscrire | — |
| GET | `/meals/{id}/registrations` | Lister les convives | — |

### 4.3 Le calcul de répartition des coûts

Renvoyé dans le détail du repas (`GET /meals/{id}`), recalculé **à la volée** à
chaque appel (donc toujours à jour selon les inscriptions du moment) :

```json
"repartition": {
  "prix_par_personne": 12.5,
  "nombre_inscrits": 2,
  "places_restantes": 0,
  "cout_total": 25.0,
  "contribution_par_convive": 12.5
}
```

**Règle retenue** (à expliquer en soutenance) :
- chaque convive contribue à hauteur du **prix par personne** fixé par le cuisinier
  (`contribution_par_convive = prix_par_personne`) ;
- le **coût total** collecté = `prix_par_personne × nombre_inscrits` ; il évolue
  donc **en fonction du nombre d'inscrits actuels**.

> **Important** : conformément au périmètre, **aucun paiement réel** n'est effectué.
> On calcule et on **affiche** seulement les montants ; le règlement se fait hors
> plateforme.

### 4.4 Cas limites gérés (le point clé de cette étape)

| Situation | Réponse |
|---|---|
| Inscription à un repas complet | **409** « Ce repas est complet » |
| Double inscription au même repas | **409** « Vous êtes déjà inscrit à ce repas » |
| Cuisinier qui s'inscrit à son propre repas | **400** |
| Désinscription alors qu'on n'est pas inscrit | **404** |
| Modifier / supprimer le repas d'un **autre** utilisateur | **403** |
| Repas inexistant | **404** |
| Réduire `nombre_max_convives` sous le nombre d'inscrits | **400** |
| Accès sans jeton JWT | **401** |

Concrètement : on **ne peut agir que sur ses propres repas** (vérification
`meal.cuisinier_id == current_user.id`), et l'intégrité des inscriptions est
protégée à la fois côté code et par la contrainte d'unicité en base (étape 2).

### 4.5 Tester chaque route

> L'API tourne (`docker compose up -d`). Exemple de scénario complet :

```bash
BASE=http://localhost:8000

# Créer 2 comptes (cuisinier + convive) et récupérer leurs tokens
curl -X POST $BASE/auth/register -H "Content-Type: application/json" \
  -d '{"nom":"Alice","email":"alice@m.fr","password":"password123"}'
curl -X POST $BASE/auth/register -H "Content-Type: application/json" \
  -d '{"nom":"Bob","email":"bob@m.fr","password":"password123"}'
ALICE=$(curl -s -X POST $BASE/auth/login -H "Content-Type: application/json" \
  -d '{"email":"alice@m.fr","password":"password123"}' | python3 -c "import sys,json;print(json.load(sys.stdin)['access_token'])")
BOB=$(curl -s -X POST $BASE/auth/login -H "Content-Type: application/json" \
  -d '{"email":"bob@m.fr","password":"password123"}' | python3 -c "import sys,json;print(json.load(sys.stdin)['access_token'])")

# Alice crée un repas (max 2 convives)
MID=$(curl -s -X POST $BASE/meals -H "Authorization: Bearer $ALICE" -H "Content-Type: application/json" \
  -d '{"titre":"Couscous","date_heure":"2026-07-01T19:30:00Z","latitude":48.85,"longitude":2.35,"prix_par_personne":12.5,"nombre_max_convives":2}' \
  | python3 -c "import sys,json;print(json.load(sys.stdin)['id'])")

# Bob s'inscrit, puis on regarde la répartition
curl -X POST $BASE/meals/$MID/register -H "Authorization: Bearer $BOB"
curl $BASE/meals/$MID -H "Authorization: Bearer $ALICE"      # voir "repartition"

# Lister les convives
curl $BASE/meals/$MID/registrations -H "Authorization: Bearer $ALICE"

# Bob se désinscrit
curl -X DELETE $BASE/meals/$MID/register -H "Authorization: Bearer $BOB"
```

### 4.6 Résultats constatés lors de la validation

- Création / liste / détail / modification / suppression : **OK**.
- Inscription, désinscription, liste des convives : **OK**.
- **Répartition correcte** : 1 inscrit → `cout_total` 12.5 ; 2 inscrits → 25.0 ;
  après changement de prix à 15 → 30.0.
- **Tous les cas limites** du tableau 4.4 renvoient le bon code (409 / 400 / 403 /
  404 / 401), vérifiés un par un.
- Données de test supprimées après vérification.

---

## Étape 5 — Frontend React (Vite + Bootstrap)

### 5.0 Objectif de l'étape

Créer l'interface utilisateur qui consomme l'API : inscription, connexion (avec
stockage du JWT), liste des repas, détail d'un repas (convives + répartition +
inscription), et formulaire de création de repas. Le tout conteneurisé et ajouté
au `docker-compose`.

### 5.1 Technologies du frontend

| Outil | Rôle |
|---|---|
| **React** | Bibliothèque d'interface à base de composants. |
| **Vite** | Outil de développement/build ultra-rapide (serveur de dev + bundler). |
| **Bootstrap** | Framework CSS pour un rendu responsive et propre sans écrire de CSS. |
| **react-router-dom** | Navigation entre les pages (URL → composant). |
| **axios** | Client HTTP pour appeler l'API (avec intercepteur pour le JWT). |

### 5.2 Structure des fichiers

```
frontend/
├── Dockerfile / .dockerignore   # Image Node + Vite (mode dev)
├── package.json                 # Dépendances et scripts npm
├── vite.config.js               # Config Vite (host, port, polling Docker)
├── index.html                   # Page hôte avec <div id="root">
├── .env / .env.example          # VITE_API_URL (URL de l'API)
└── src/
    ├── main.jsx                 # Point d'entrée : Router + AuthProvider + Bootstrap
    ├── App.jsx                  # Déclaration des routes (pages)
    ├── api/client.js            # Instance axios + intercepteur JWT
    ├── context/AuthContext.jsx  # État de connexion global (token, user)
    ├── components/
    │   ├── NavBar.jsx           # Barre de navigation
    │   └── ProtectedRoute.jsx   # Garde de route (redirige si non connecté)
    └── pages/
        ├── Login.jsx            # Connexion
        ├── Register.jsx         # Inscription
        ├── MealList.jsx         # Liste des repas
        ├── MealDetail.jsx       # Détail + convives + répartition + inscription
        └── MealCreate.jsx       # Formulaire de création
```

### 5.3 Points techniques à savoir expliquer

- **URL de l'API par variable d'environnement** : `VITE_API_URL` (préfixe `VITE_`
  obligatoire pour que Vite l'expose au code). Jamais d'URL en dur.
- **Stockage du JWT** : à la connexion, le jeton est enregistré dans le
  `localStorage` du navigateur (il survit au rechargement). Un **intercepteur
  axios** (`api/client.js`) ajoute automatiquement l'en-tête
  `Authorization: Bearer <token>` à **chaque** requête → les routes protégées
  fonctionnent sans répéter le code.
- **Contexte React (`AuthContext`)** : partage l'état de connexion (token + profil)
  dans toute l'app sans le transmettre manuellement de composant en composant.
- **Routes protégées** (`ProtectedRoute`) : si pas de token, redirection vers
  `/login`.
- **CORS (côté backend)** : le navigateur interdit par défaut qu'une page de
  `localhost:5173` appelle `localhost:8000`. On a donc ajouté le middleware
  **CORS** dans FastAPI (`main.py`) pour autoriser explicitement l'origine du
  frontend (liste configurable via la variable `CORS_ORIGINS`).
- **Docker** : un volume **anonyme** `/app/node_modules` est ajouté pour éviter que
  le montage du code local n'écrase les dépendances installées dans le conteneur.

### 5.4 Lancer toute la stack

```bash
cd cuisine
docker compose up --build      # lance base + backend + frontend
```

Accès :
- **Frontend** : http://localhost:5173
- **API (doc Swagger)** : http://localhost:8000/docs

### 5.5 Tester le parcours complet depuis le navigateur

1. Ouvrir **http://localhost:5173** → on est redirigé vers la connexion.
2. Cliquer sur **Inscrivez-vous**, créer un compte → connexion automatique.
3. On arrive sur **Repas du quartier** (liste vide au début).
4. Cliquer **+ Proposer un repas**, remplir le formulaire, valider.
5. Le repas apparaît dans la **liste** ; cliquer **Voir le détail**.
6. Le détail affiche infos, **convives** et **répartition des coûts**.
7. Avec un **autre compte** (déconnexion puis nouvelle inscription), ouvrir ce
   repas et cliquer **S'inscrire** → la liste des convives et la répartition se
   mettent à jour ; le bouton devient **Se désinscrire**.

### 5.6 Résultats constatés lors de la validation

- Les 3 conteneurs démarrent (`db`, `backend`, `frontend`).
- Le serveur Vite sert l'application (HTTP 200 sur `/` et `/src/main.jsx`).
- **Le code React compile** sans erreur (`vite build` : 92 modules transformés).
- **CORS** : la requête preflight et les appels depuis l'origine `localhost:5173`
  renvoient bien l'en-tête `access-control-allow-origin`.
- Le **parcours d'API du navigateur simulé** (inscription → connexion → création de
  repas, avec en-tête `Origin`) renvoie 201 / 200 à chaque étape.

---

## Étape 6 — Carte (Leaflet + OpenStreetMap)

### 6.0 Objectif de l'étape

Afficher les repas sur une **carte** (un marqueur par repas), rendre les marqueurs
cliquables (aperçu + lien vers le détail), centrer la carte sur l'utilisateur, et
améliorer la **saisie du lieu** dans le formulaire de création (adresse géocodée ou
clic sur la carte plutôt que des coordonnées brutes).

### 6.1 Pourquoi adresse ET latitude/longitude ?

Question légitime : pourquoi ne pas stocker l'adresse au lieu des coordonnées ?
- **En base, on garde latitude/longitude** : c'est ce dont une carte a besoin pour
  placer un marqueur (et, plus tard, pour calculer des distances/proximité). Une
  adresse texte ne se place pas directement sur une carte.
- **Côté utilisateur, on saisit une adresse** (personne ne connaît ses coordonnées
  GPS). On la convertit en coordonnées par **géocodage**.

On combine donc les deux : interface en **adresse**, stockage en **coordonnées**.

### 6.2 Technologies ajoutées

| Outil | Rôle |
|---|---|
| **Leaflet** | Bibliothèque de cartes interactives, légère, open source. |
| **react-leaflet** | Composants React pour Leaflet (`MapContainer`, `Marker`, `Popup`…). |
| **OpenStreetMap** | Fond de carte **gratuit et sans clé d'API** (tuiles). |
| **Nominatim** | Service de **géocodage** d'OpenStreetMap (adresse ⇄ coordonnées), gratuit, sans clé. |

> **Pourquoi pas Google Maps ?** Google Maps exige une clé d'API et une carte
> bancaire au-delà d'un quota. Leaflet + OpenStreetMap est gratuit et sans clé.

### 6.3 Fichiers créés / modifiés

```
frontend/src/
├── leafletIcons.js              # (nouveau) correctif des icônes de marqueur avec Vite
├── pages/MapPage.jsx            # (nouveau) carte avec un marqueur par repas
├── components/LocationPicker.jsx# (nouveau) choix du lieu (adresse + clic carte)
├── pages/MealCreate.jsx         # (modifié) utilise LocationPicker au lieu de lat/lon bruts
├── main.jsx                     # (modifié) import du CSS Leaflet
├── App.jsx                      # (modifié) route /map
└── components/NavBar.jsx        # (modifié) lien "Carte"
```

### 6.4 Points techniques à savoir expliquer

- **Un marqueur par repas** : `MapPage` récupère les repas via l'API et place un
  `<Marker position={[latitude, longitude]}>` pour chacun. Le `<Popup>` affiche
  titre, date, prix et un lien vers le détail.
- **Centrage sur l'utilisateur** : on utilise l'API `navigator.geolocation` du
  navigateur. En cas de refus ou d'indisponibilité, on retombe sur une **position
  par défaut** (Paris).
- **Saisie du lieu (LocationPicker)** : deux façons de définir le point —
  (1) **recherche d'adresse** → géocodage Nominatim → coordonnées ;
  (2) **clic sur la carte** → coordonnées + géocodage **inverse** pour retrouver
  l'adresse. Le résultat (lat, lon) est remonté au formulaire ; le lieu est
  **obligatoire** avant de valider.
- **Correctif des icônes** (`leafletIcons.js`) : avec un bundler, Leaflet ne
  retrouve pas seul ses images de marqueur ; on les importe et on les déclare
  explicitement.
- **CSS Leaflet** : importé dans `main.jsx`, sinon la carte s'affiche cassée.

### 6.5 Tester

> La stack tourne (`docker compose up`). Frontend : http://localhost:5173

1. Se connecter, aller sur **Proposer un repas**.
2. Dans **Lieu du repas** : taper une adresse (ex. « Tour Eiffel, Paris ») puis
   **Rechercher** — le marqueur se place ; ou **cliquer** directement sur la carte.
   Les coordonnées s'affichent sous la carte.
3. Compléter et valider le repas.
4. Aller sur **Carte** (menu) : le repas apparaît comme **marqueur**. Cliquer
   dessus → aperçu (titre, date, prix) + lien **Voir le détail**.
5. Si le navigateur demande l'autorisation de géolocalisation, accepter pour
   centrer la carte sur sa position (sinon centrage par défaut).

### 6.6 Résultats constatés lors de la validation

- **Le code compile** avec la carte (`vite build` : 142 modules, 0 erreur).
- **Fond de carte OSM** accessible sans clé (tuile `HTTP 200`, `image/png`).
- **Géocodage Nominatim** opérationnel sans clé : adresse → coordonnées
  (« Tour Eiffel » → 48.858, 2.294) et coordonnées → adresse (géocodage inverse).
- Les repas exposent `latitude`/`longitude` via l'API → directement exploitables
  comme marqueurs.

> Remarque : Nominatim impose un usage raisonnable (≈ 1 requête/seconde). C'est
> largement suffisant pour cette application ; à fort trafic, on installerait sa
> propre instance de géocodage.

---

## Étape 7 — Chat en temps réel (WebSockets FastAPI)

### 7.0 Objectif de l'étape

Permettre aux participants d'un repas (cuisinier + convives inscrits) d'échanger
des messages **en temps réel**, avec **persistance** en base, **historique** au
chargement, et **accès restreint** aux seuls participants.

### 7.1 Pourquoi WebSocket plutôt que REST classique ?

Une API REST fonctionne en « question/réponse » : le client demande, le serveur
répond. Pour un chat, il faudrait redemander en boucle (« polling »). Le
**WebSocket** ouvre une connexion **permanente** : le serveur peut **pousser** un
nouveau message instantanément à tous les participants connectés. FastAPI gère les
WebSockets nativement (via `uvicorn[standard]`), sans dépendance supplémentaire.

### 7.2 Fichiers créés / modifiés

```
backend/app/
├── schemas/message.py        # (nouveau) schéma MessageRead (+ auteur)
├── routers/chat.py           # (nouveau) WebSocket + historique REST + room manager
└── main.py                   # (modifié) enregistre le routeur chat

frontend/src/
├── components/Chat.jsx        # (nouveau) interface de chat temps réel
└── pages/MealDetail.jsx       # (modifié) affiche le chat (participants seulement)
```

### 7.3 Fonctionnement côté backend

- **`ConnectionManager`** : garde en mémoire les connexions actives **regroupées par
  repas** (une « salle » / room par `meal_id`). À la réception d'un message, il le
  **diffuse** (`broadcast`) à tous les sockets de cette salle.
- **Route WebSocket** `/ws/meals/{meal_id}/chat` :
  1. **authentifie** l'utilisateur via le jeton passé en paramètre d'URL
     (`?token=...`) — voir encadré ci-dessous ;
  2. vérifie qu'il est **participant** (cuisinier ou convive inscrit), sinon ferme
     la connexion (refus) ;
  3. à chaque message reçu : **persiste** dans la table `Message`, puis **diffuse**
     à tous les participants connectés.
- **Route REST** `/meals/{meal_id}/messages` : renvoie l'**historique** (participants
  seulement, sinon 403).

> **Authentification WebSocket** : l'API WebSocket du navigateur ne permet pas
> d'envoyer un en-tête `Authorization`. On transmet donc le JWT en **paramètre
> d'URL** (`?token=...`), validé exactement comme pour les routes REST. Le contrôle
> « participant » est fait **avant** d'accepter la connexion.

### 7.4 Fonctionnement côté frontend

- À l'ouverture du détail d'un repas (si on est participant) : on **charge
  l'historique** (REST) puis on **ouvre le WebSocket**.
- Les nouveaux messages arrivent via `ws.onmessage` et s'affichent **en direct**.
- À l'envoi, on **n'ajoute pas** le message localement : il revient par la diffusion
  serveur (et un **anti-doublon par `id`** évite tout affichage en double).
- Le chat n'est rendu que pour les **participants** (cuisinier ou convive inscrit).

### 7.5 Tester avec deux utilisateurs (navigateur)

1. **Deux navigateurs** (ou une fenêtre normale + une fenêtre privée).
2. Fenêtre A : se connecter en tant qu'**Alice**, créer un repas.
3. Fenêtre B : se connecter en tant que **Bob**, ouvrir ce repas, cliquer
   **S'inscrire** (Bob devient participant).
4. Dans les deux fenêtres, ouvrir le détail du repas : le **chat** apparaît.
5. Écrire un message dans une fenêtre → il apparaît **instantanément** dans l'autre.
6. Recharger une page → l'**historique** se recharge.
7. Un **3e utilisateur non inscrit** n'a pas le chat (et le serveur refuse sa
   connexion WebSocket / sa requête d'historique).

### 7.6 Résultats constatés lors de la validation

Test automatisé à deux clients WebSocket (Alice cuisinier, Bob convive) :

- **Temps réel** : Alice et Bob reçoivent **les deux** messages en direct. ✅
- **Persistance** : les 4 messages échangés sont bien enregistrés en base. ✅
- **Historique** : la route REST les renvoie dans l'ordre chronologique. ✅
- **Restriction** : un non-participant (Carol) est **refusé** — `403` sur l'historique
  REST et **handshake WebSocket rejeté** ; un **jeton invalide** est aussi rejeté. ✅

> Aucune difficulté bloquante rencontrée sur les WebSockets : le **plan B (polling)**
> documenté dans le cadrage n'a pas été nécessaire.

---

## Étape 8 — Système de notation (réputation)

### 8.0 Objectif de l'étape

Permettre, **après un repas passé**, au cuisinier de noter ses convives et aux
convives de noter le cuisinier (note + commentaire), empêcher les doublons,
n'autoriser que les participants effectifs, et **afficher la réputation** (note
moyenne + nombre d'avis) sur les profils.

### 8.1 Fichiers créés / modifiés

```
backend/app/
├── models/rating.py          # (modifié) contrainte d'unicité (noteur, noté, repas)
├── participants.py           # (nouveau) helper partagé "is_participant" (chat + notes)
├── routers/chat.py           # (modifié) utilise le helper partagé
├── schemas/rating.py         # (nouveau) RatingCreate, RatingRead, Reputation, UserProfile
├── routers/ratings.py        # (nouveau) POST/GET des notes d'un repas
├── routers/users.py          # (nouveau) réputation + profil d'un utilisateur
├── schemas/meal.py + routers/meals.py  # (modifié) le détail expose le cuisinier (id+nom)
└── main.py                   # (modifié) enregistre les routeurs ratings + users

frontend/src/
├── components/ReputationBadge.jsx  # (nouveau) badge "★ moyenne (n avis)"
├── components/RatingSection.jsx    # (nouveau) interface de notation (repas passé)
├── pages/UserProfile.jsx           # (nouveau) profil + avis reçus
├── pages/MealDetail.jsx            # (modifié) cuisinier, réputations, section notation
└── App.jsx                         # (modifié) route /users/:id
```

### 8.2 Les règles métier (le cœur de l'étape)

| Règle | Comportement |
|---|---|
| Repas **pas encore passé** | refus **400** (« on ne peut noter qu'après le repas ») |
| Noteur **non-participant** | refus **403** |
| **Personne notée** non-participante | refus **400** |
| **Auto-notation** (se noter soi-même) | refus **400** |
| Sens **convive → convive** | refus **400** (seul le couple cuisinier ⇄ convive est permis) |
| **Doublon** (même noteur/noté/repas) | refus **409** (+ contrainte d'unicité en base) |
| Note hors 1–5 | refus **422** (validation Pydantic) + `CheckConstraint` en base |

> **Double protection des doublons** : vérification dans le code **et** contrainte
> `UniqueConstraint(noteur_id, note_id, repas_id)` ajoutée par migration Alembic.
> Même si deux requêtes arrivaient en même temps, la base refuserait le doublon.

### 8.3 La réputation

- `GET /users/{id}/reputation` → `{ note_moyenne, nombre_avis }` calculés par une
  requête d'agrégation SQL (`AVG`, `COUNT`) sur les notes **reçues**.
- `GET /users/{id}` → profil complet : réputation + **liste des avis reçus**
  (avec commentaires et nom du noteur).
- Note moyenne arrondie à 2 décimales ; `null` si aucun avis.

### 8.4 Côté React

- **`ReputationBadge`** : affiche « ★ moyenne (n avis) » (ou « Pas encore d'avis »)
  à côté du cuisinier et de chaque convive ; les noms sont des liens vers le profil.
- **`RatingSection`** : visible seulement si le repas est **passé** et qu'on est
  **participant**. Le cuisinier voit un formulaire par convive ; un convive voit un
  formulaire pour le cuisinier. Une personne déjà notée affiche « ✓ déjà noté »
  (blocage des doublons aussi côté interface).
- **`UserProfile`** (`/users/:id`) : note moyenne, nombre d'avis, et avis reçus.

### 8.5 Tester

> Astuce : pour tester la notation, créer un repas avec une **date passée** (le
> formulaire accepte une date/heure dans le passé), s'y inscrire avec un 2e compte,
> puis ouvrir le détail : la section **Notations** apparaît.

Parcours navigateur :
1. Alice crée un repas avec une **date passée**.
2. Bob (2e compte) ouvre ce repas et **s'inscrit**.
3. Dans le détail (les deux comptes) : la section **Notations** apparaît.
4. Bob note Alice (1–5 + commentaire) ; Alice note Bob.
5. Réessayer de noter la même personne → bloqué (« ✓ déjà noté »).
6. Ouvrir le **profil** d'Alice (clic sur son nom) → note moyenne + avis.

### 8.6 Résultats constatés lors de la validation

Tests API automatisés sur un repas passé (Alice cuisinier ; Bob, Carol convives ;
Dave non-participant) :

- Convive → cuisinier : **201** ; cuisinier → convive : **201**. ✅
- Doublon : **409**. ✅
- Sens convive → convive : **400**. ✅
- Non-participant : **403**. ✅
- Repas futur : **400** ; auto-notation : **400**. ✅
- **Réputation** : après notes 5 (Bob) et 3 (Carol) sur Alice → moyenne **4.0**,
  **2 avis** (conforme à la moyenne calculée directement en base). ✅
- Profil : réputation + avis reçus (avec commentaires) renvoyés correctement. ✅

---

## Étape 9 — Qualité, sécurité (OWASP) et PWA

### 9.0 Objectif de l'étape

Renforcer et **auditer** la sécurité (validation, protection des routes, fuites,
mots de passe, jetons, en-têtes, CORS, HTTPS), puis rendre l'application
**installable** (PWA).

### 9.1 Audit de sécurité réalisé

| Vérification | Résultat |
|---|---|
| **Protection des routes** | Seules `/auth/register` et `/auth/login` sont publiques ; **toutes** les autres exigent un JWT valide. ✅ |
| **Validation des entrées** | Assurée par **Pydantic** (types, email, longueurs, note 1–5) → erreurs **422** avant la logique métier. ✅ |
| **Pas de fuite de données** | `hashed_password` n'apparaît dans **aucun** schéma de sortie ; les réponses n'exposent que des données publiques (nom, réputation…). ✅ |
| **Mots de passe** | Hachés avec **bcrypt** (sel aléatoire), jamais en clair ; le hash reste cantonné à `security.py` / `models` / `auth.py`. ✅ |
| **Jetons JWT** | Champ `exp` présent → un **jeton expiré est refusé (401)** ; un **jeton mal signé est refusé (401)** ; clé secrète **depuis l'environnement**, jamais en dur. ✅ |
| **Injections SQL** | Évitées par l'**ORM** SQLAlchemy (requêtes paramétrées). ✅ |
| **Énumération de comptes** | Connexion : message identique que l'email existe ou non. ✅ |

> Tests rejoués : forge d'un jeton **expiré** et d'un jeton **mal signé** → les deux
> renvoient **401** sur `/auth/me`.

### 9.2 En-têtes de sécurité (OWASP)

Un middleware (`main.py`) ajoute à **chaque réponse** :

| En-tête | Protège contre |
|---|---|
| `X-Content-Type-Options: nosniff` | interprétation hasardeuse du type de contenu (MIME sniffing) |
| `X-Frame-Options: DENY` | inclusion dans une iframe (clickjacking) |
| `Referrer-Policy: no-referrer` | fuite de l'URL de provenance |
| `Permissions-Policy: …` | usage non désiré de la géoloc / micro / caméra |

### 9.3 CORS

CORS est **restreint** : origines limitées à celles du frontend (variable
`CORS_ORIGINS`), méthodes et en-têtes **explicites** (`Authorization`,
`Content-Type`). L'authentification se faisant par **jeton Bearer** (pas de
cookie), `allow_credentials` est à **False**.

### 9.4 HTTPS en production (reverse proxy)

En développement on travaille en **HTTP sur `localhost`** (cas autorisé). En
production, on place un **reverse proxy** (ex. **NGINX**) **devant** le frontend et
l'API : il **termine le TLS** (HTTPS) à un seul endroit et relaie en interne.

- Certificats : gratuits via **Let's Encrypt** (certbot).
- Le proxy ajoute l'en-tête **HSTS** (`Strict-Transport-Security`), qui n'a de sens
  que derrière HTTPS.
- Il doit gérer la **montée en WebSocket** (`Upgrade`/`Connection`) pour le chat.

Exemple complet et commenté : **`deploy/nginx.https.example.conf`**.

### 9.5 PWA (Progressive Web App)

On utilise **`vite-plugin-pwa`** (solution standard) qui génère le **manifeste** et
un **service worker** (via Workbox), et injecte automatiquement son enregistrement.

- **Manifeste** (`/manifest.webmanifest`) : `name`, `short_name`, `start_url`,
  `display: standalone` (s'ouvre comme une app, sans barre d'URL), `theme_color`,
  et **icônes 192/512** (+ une icône `maskable` pour Android, + `apple-touch-icon`
  pour iOS).
- **Service worker** : met en cache les ressources (précache) → l'app se lance
  vite et reste utilisable dans de mauvaises conditions réseau. Activé aussi en dev
  (`devOptions.enabled`) pour faciliter la vérification.
- **Icônes** : générées en PNG (192, 512, 180).

### 9.6 Vérifier l'installabilité de la PWA

**Dans le navigateur (Chrome/Edge, sur http://localhost:5173) :**
1. Ouvrir les **DevTools** → onglet **Application**.
2. **Manifest** : le nom, les couleurs et les icônes s'affichent sans erreur.
3. **Service Workers** : un service worker est **activé** (status *activated*).
4. Un bouton/icône **« Installer »** apparaît dans la barre d'adresse (ou menu
   ⋮ → « Installer CuisineEnsemble »).
5. **Lighthouse** → catégorie *PWA* : critère **« Installable »** vérifié.

**Sur mobile (Android/Chrome) :** ouvrir l'URL → menu ⋮ → **« Ajouter à l'écran
d'accueil »** ; l'app s'installe avec son icône et s'ouvre en plein écran.

### 9.7 Résultats constatés lors de la validation

- Audit sécurité : routes protégées, aucune fuite de hash, jeton expiré/mal signé
  rejeté (401), en-têtes de sécurité présents, CORS restreint. ✅
- PWA : manifeste valide servi, icônes en **200**, **service worker** enregistré
  (dev) et **`sw.js` + précache** générés au build de production. ✅

---

## Outil — Script de peuplement (seed)

Pour tester l'application sans tout saisir à la main, `backend/seed.py` remplit la
base avec un jeu de données réaliste.

**Lancement** (la stack doit tourner) :
```bash
docker compose exec backend python seed.py
```

**Contenu créé** :
- **6 utilisateurs** (mot de passe commun : `password123`) — `alice@demo.fr`,
  `bob@demo.fr`, `carla@demo.fr`, `david@demo.fr`, `emma@demo.fr`, `farid@demo.fr` ;
- **6 repas** aux **coordonnées variées** (Paris, Lyon, Marseille, Bordeaux), dont
  un repas **passé** (« Soirée raclette ») pour tester la **notation** ;
- **9 inscriptions** et **6 messages** de chat.

**À savoir** : le script **remet à zéro** les données métier avant d'insérer (il est
donc **idempotent** : on peut le relancer sans créer de doublons). À réserver au
développement.

---

## Versioning — Créer un dépôt GitHub et pousser le projet

Le projet est suivi avec **Git** (historique commit par commit). Cette section
explique comment publier ce dépôt local sur **GitHub** pour le sauvegarder, le
partager et le présenter.

### 1. Créer le dépôt vide sur GitHub

1. Se connecter sur **https://github.com**.
2. Cliquer sur **New** (ou **+ → New repository**).
3. **Repository name** : par exemple `cuisine-ensemble`.
4. Choisir **Private** (recommandé pour un projet scolaire) ou **Public**.
5. **Important** : ne **rien** cocher (pas de README, .gitignore ni licence) — le
   projet existe déjà en local, on veut un dépôt **vide** pour éviter les conflits.
6. Cliquer **Create repository**. GitHub affiche alors l'URL du dépôt, par ex. :
   `https://github.com/<utilisateur>/cuisine-ensemble.git`.

### 2. S'authentifier auprès de GitHub

GitHub n'accepte plus le mot de passe classique pour pousser. Deux options :

- **HTTPS + jeton (le plus simple pour débuter)** : créer un **Personal Access
  Token** sur GitHub → *Settings → Developer settings → Personal access tokens →
  Tokens (classic) → Generate new token*, en cochant la portée **`repo`**. Ce jeton
  servira de **mot de passe** au moment du `git push`. (À garder secret.)
- **SSH (plus pratique à la longue)** : générer une clé avec
  `ssh-keygen -t ed25519 -C "mkaba2385@gmail.com"`, puis ajouter le contenu de
  `~/.ssh/id_ed25519.pub` dans *GitHub → Settings → SSH and GPG keys*. L'URL du
  dépôt devient alors `git@github.com:<utilisateur>/cuisine-ensemble.git`.

### 3. Lier le dépôt local et pousser

Depuis le dossier `cuisine/` :

```bash
# Associer le dépôt distant (remplacer <utilisateur>)
git remote add origin https://github.com/<utilisateur>/cuisine-ensemble.git

# S'assurer que la branche s'appelle bien "main"
git branch -M main

# Premier envoi (push) de tout l'historique
git push -u origin main
```

En HTTPS, Git demande l'**identifiant** (nom d'utilisateur GitHub) et le **mot de
passe** (= le **jeton** créé à l'étape 2).

### 4. Envois suivants

Après chaque nouvelle série de modifications :

```bash
git add .
git commit -m "Description du changement"
git push
```

### 5. Cas particulier de cette machine (Git non installé en local)

Sur la machine de développement, Git n'est pas installé : on l'utilise **via
Docker** (image `alpine/git`), sous l'identité de l'utilisateur. La commande de
push équivalente, en plaçant le jeton dans l'URL (à ne **pas** committer) :

```bash
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -e GIT_AUTHOR_NAME="Moussa Kaba" -e GIT_AUTHOR_EMAIL="mkaba2385@gmail.com" \
  -e GIT_COMMITTER_NAME="Moussa Kaba" -e GIT_COMMITTER_EMAIL="mkaba2385@gmail.com" \
  -v "$PWD:/git" -w /git alpine/git -c safe.directory=/git \
  push https://<jeton>@github.com/<utilisateur>/cuisine-ensemble.git main
```

> Pour installer Git nativement (recommandé à terme) :
> `sudo apt install git -y` (saisir son mot de passe), puis utiliser les commandes
> `git` standard des sections 3 et 4.
