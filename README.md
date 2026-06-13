# 🍲 CuisineEnsemble

**Plateforme web et mobile (PWA) de repas partagés de quartier.**
Un habitant « cuisinier » propose un repas ; d'autres s'y inscrivent comme
« convives ». L'application gère la répartition des coûts, un chat de groupe en
temps réel, une carte des repas à proximité et un système de notation mutuelle.

> Le paiement réel est hors périmètre : les montants dus sont **calculés et
> affichés**, mais aucune transaction bancaire n'est effectuée.

---

## ✨ Fonctionnalités

- **Comptes & sécurité** : inscription / connexion, mots de passe hachés (bcrypt),
  authentification par jeton **JWT**.
- **Repas** : création, liste, détail, modification et suppression de ses repas.
- **Inscriptions** : s'inscrire / se désinscrire, avec gestion des cas limites
  (repas complet, double inscription…).
- **Répartition des coûts** : contribution par convive calculée automatiquement.
- **Carte** : repas localisés sur une carte **Leaflet + OpenStreetMap** (sans clé).
- **Chat temps réel** : un fil de discussion par repas via **WebSocket**.
- **Notations** : cuisinier et convives se notent après le repas ; réputation
  (note moyenne + nombre d'avis) sur les profils.
- **PWA** : application installable sur mobile.

---

## 🧱 Stack technique

| Couche | Technologies |
|---|---|
| **Frontend** | React + Vite, Bootstrap, PWA |
| **Backend** | Python + FastAPI (REST + WebSocket), JWT |
| **Base de données** | PostgreSQL + SQLAlchemy + migrations Alembic |
| **Carte** | Leaflet + OpenStreetMap |
| **Conteneurisation** | Docker + Docker Compose |

---

## 📂 Structure du projet

```
cuisine/
├── docker-compose.yml        # Orchestration : base + backend + frontend
├── .env.example              # Modèle de configuration (à copier en .env)
├── backend/                  # API FastAPI
│   ├── app/                  # Code applicatif (models, routers, schemas…)
│   ├── alembic/              # Migrations de base de données
│   ├── tests/                # Tests automatisés (pytest)
│   └── seed.py               # Script de données de démonstration
├── frontend/                 # Application React (Vite)
│   ├── src/                  # Composants, pages, styles
│   └── .env.example          # Config front (URL de l'API)
├── deploy/                   # Exemple de configuration HTTPS (NGINX)
└── docs/                     # Documentation technique détaillée
```

---

## ✅ Prérequis (Windows 11)

1. **Docker Desktop** pour Windows — <https://www.docker.com/products/docker-desktop/>
   - À l'installation, laisser activé le **backend WSL 2** (recommandé par Docker).
   - Lancer Docker Desktop et attendre qu'il affiche **« Engine running »**.
2. **Git** (facultatif, pour cloner) — <https://git-scm.com/download/win>
3. Un terminal : **PowerShell** ou **Windows Terminal** (fournis avec Windows 11).

> Tout s'exécute dans des conteneurs Docker : **inutile d'installer Python, Node ou
> PostgreSQL** sur la machine.

---

## 🚀 Installation et démarrage (Windows 11)

Ouvrir **PowerShell**, puis :

### 1. Récupérer le projet

```powershell
# Avec Git :
git clone <url-du-depot> cuisine
cd cuisine
# (ou bien décompresser l'archive du projet et faire : cd cuisine)
```

### 2. Créer les fichiers de configuration

```powershell
Copy-Item .env.example .env
Copy-Item frontend\.env.example frontend\.env
```

### 3. Renseigner une clé secrète JWT

Ouvrir le fichier `.env` (par ex. avec le Bloc-notes) et remplacer la valeur de
`JWT_SECRET_KEY`. Pour générer une clé aléatoire dans PowerShell :

```powershell
-join ((1..64) | ForEach-Object { '{0:x}' -f (Get-Random -Minimum 0 -Maximum 16) })
```

Copier le résultat dans `.env` :

```
JWT_SECRET_KEY=la_valeur_générée_ci_dessus
```

### 4. Construire et lancer toute la stack

```powershell
docker compose up --build
```

Laisser ce terminal ouvert (il affiche les logs). Attendre que la base soit
**healthy** et que le backend et le frontend soient démarrés.

### 5. Créer les tables (migrations) — à faire une fois

Dans un **second** terminal PowerShell, depuis le dossier `cuisine` :

```powershell
docker compose exec backend alembic upgrade head
```

### 6. (Optionnel) Charger des données de démonstration

```powershell
docker compose exec backend python seed.py
```

Comptes créés (mot de passe commun **`password123`**) :
`alice@demo.fr`, `bob@demo.fr`, `carla@demo.fr`, `david@demo.fr`,
`emma@demo.fr`, `farid@demo.fr`.

### 7. Ouvrir l'application

| Service | URL |
|---|---|
| **Application (frontend)** | <http://localhost:5173> |
| **API** | <http://localhost:8000> |
| **Documentation interactive de l'API (Swagger)** | <http://localhost:8000/docs> |

Pour **arrêter** : revenir au premier terminal et faire `Ctrl + C`, puis :

```powershell
docker compose down          # arrête et supprime les conteneurs
docker compose down -v       # idem + efface aussi les données de la base
```

---

## ⚙️ Variables d'environnement

Définies dans `.env` (racine) — modèle dans `.env.example` :

| Variable | Rôle | Exemple |
|---|---|---|
| `POSTGRES_USER` | Utilisateur PostgreSQL | `cuisine` |
| `POSTGRES_PASSWORD` | Mot de passe PostgreSQL | `change_me` |
| `POSTGRES_DB` | Nom de la base | `cuisine_ensemble` |
| `POSTGRES_HOST` | Hôte de la base (nom du service Docker) | `db` |
| `POSTGRES_PORT` | Port PostgreSQL | `5432` |
| `JWT_SECRET_KEY` | **Secret** de signature des jetons JWT | *(clé aléatoire)* |
| `JWT_ALGORITHM` | Algorithme de signature | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Durée de validité d'un jeton (minutes) | `60` |
| `CORS_ORIGINS` | Origines autorisées à appeler l'API | `http://localhost:5173` |
| `VITE_API_URL` | URL de l'API utilisée par le frontend | `http://localhost:8000` |

> Le fichier `.env` contient des secrets : il n'est **jamais** versionné
> (voir `.gitignore`). Seul `.env.example` l'est, comme documentation.

---

## 🧪 Lancer les tests

Les tests du backend (pytest) couvrent l'authentification, le cœur métier (repas,
inscriptions, répartition), les notations et le chat — **cas nominaux et cas
limites**. Ils s'exécutent contre une base de test **dédiée** (`..._test`), sans
toucher aux données de développement.

La stack doit être démarrée (`docker compose up`). Dans un second terminal :

```powershell
# 1) Installer les dépendances de test dans le conteneur (une fois par session)
docker compose exec backend pip install -r requirements-dev.txt

# 2) Lancer la suite
docker compose exec backend pytest
```

Résultat attendu : tous les tests au **vert** (`42 passed`).

Options utiles :

```powershell
docker compose exec backend pytest -v             # détail test par test
docker compose exec backend pytest tests/test_auth.py   # un seul fichier
```

> Il n'y a pas (encore) de tests automatisés côté frontend ; la vérification de
> l'interface se fait manuellement dans le navigateur.

---

## 🛠️ Commandes utiles

```powershell
docker compose logs -f backend     # suivre les logs du backend
docker compose logs -f frontend    # suivre les logs du frontend
docker compose ps                  # état des conteneurs

# Migrations
docker compose exec backend alembic upgrade head     # appliquer
docker compose exec backend alembic history          # historique
docker compose exec backend alembic downgrade -1     # revenir en arrière

# Accès à la base de données
docker compose exec db psql -U cuisine -d cuisine_ensemble
```

---

## 📖 Aller plus loin

- **Documentation technique détaillée** (choix d'architecture, étape par étape) :
  [`docs/DOCUMENTATION_TECHNIQUE.md`](docs/DOCUMENTATION_TECHNIQUE.md).
- **Mise en production HTTPS** (reverse proxy) : exemple commenté dans
  [`deploy/nginx.https.example.conf`](deploy/nginx.https.example.conf).
