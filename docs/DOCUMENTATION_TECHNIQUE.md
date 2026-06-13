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

