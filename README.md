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
- **Inscriptions** : s'inscrire / se désinscrire (gestion repas complet, double
  inscription…).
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
| **Backend** | Python 3.12 + FastAPI (REST + WebSocket), JWT |
| **Base de données** | PostgreSQL 16 + SQLAlchemy + migrations Alembic |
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

# 🧰 Installation des outils sur Windows 11 (de A à Z)

Deux façons de faire tourner le projet. Choisissez **un** parcours, puis installez
seulement les outils correspondants :

| Outil | Option A — **Docker** (recommandé) | Option B — **Natif** (sans Docker) |
|---|:---:|:---:|
| WSL 2 | ✅ | — |
| Docker Desktop | ✅ | — |
| Git | ✅ | ✅ |
| Node.js | — | ✅ |
| Python | — | ✅ |
| PostgreSQL | — | ✅ |
| VS Code (éditeur) | conseillé | conseillé |

> **En résumé** : avec **Docker**, vous n'installez ni Python, ni Node, ni
> PostgreSQL — ils tournent dans des conteneurs. Avec le mode **natif**, vous
> installez chaque technologie sur Windows.

Toutes les commandes ci-dessous s'exécutent dans **PowerShell** (clic droit sur le
menu Démarrer → **Terminal**).

---

## 1. WSL 2 *(requis pour Docker)*

WSL 2 (« Windows Subsystem for Linux ») permet à Docker de faire tourner des
conteneurs Linux sur Windows.

```powershell
# Ouvrir PowerShell EN ADMINISTRATEUR, puis :
wsl --install
```

Cela installe WSL 2 et une distribution Ubuntu. **Redémarrer** le PC à la fin.
Vérifier :

```powershell
wsl --version
wsl -l -v        # la distribution doit être en VERSION 2
```

---

## 2. Docker Desktop *(Option A)*

Docker exécute la base, le backend et le frontend dans des conteneurs.

1. Télécharger : <https://www.docker.com/products/docker-desktop/> → **Download for
   Windows (AMD64)**.
2. Lancer l'installateur, **laisser cochée** l'option *« Use WSL 2 based engine »*.
3. Redémarrer si demandé, puis **lancer Docker Desktop**.
4. Dans **Settings → General** : *Use the WSL 2 based engine* doit être activé.
   Dans **Settings → Resources → WSL Integration** : activer l'intégration avec
   votre distribution Ubuntu.
5. Attendre que la barre d'état affiche **« Engine running »**.

Vérifier (dans PowerShell) :

```powershell
docker --version
docker compose version
```

---

## 3. Git

Pour récupérer le projet et gérer les versions.

1. Télécharger : <https://git-scm.com/download/win> (l'installation par défaut
   convient).
2. Configurer votre identité et la gestion des fins de ligne :

```powershell
git config --global user.name "Votre Nom"
git config --global user.email "vous@exemple.com"
git config --global core.autocrlf input
```

Vérifier :

```powershell
git --version
```

---

## 4. Node.js *(Option B — frontend natif)*

Fournit `node` et `npm` pour faire tourner le frontend React sans Docker.

1. Télécharger la version **LTS** : <https://nodejs.org/> (installer `.msi`,
   options par défaut — `npm` est inclus).
2. Vérifier :

```powershell
node -v      # v20.x ou plus
npm -v
```

---

## 5. Python 3.12 *(Option B — backend natif)*

1. Télécharger Python **3.12** : <https://www.python.org/downloads/windows/>
2. **IMPORTANT** : à la première page de l'installateur, **cocher
   « Add python.exe to PATH »**, puis *Install Now*.
3. Vérifier :

```powershell
python --version     # Python 3.12.x
pip --version
```

> Astuce : pour activer un environnement virtuel sous PowerShell, il faut parfois
> autoriser les scripts une fois :
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 6. PostgreSQL 16 *(Option B — base native)*

1. Télécharger l'installateur (EDB) : <https://www.postgresql.org/download/windows/>
   → version **16**.
2. Pendant l'installation : choisir un **mot de passe** pour le superutilisateur
   `postgres`, garder le port **5432**, installer aussi **pgAdmin 4**.
3. (Optionnel mais pratique) Ajouter PostgreSQL au PATH pour utiliser `psql` :
   ajouter `C:\Program Files\PostgreSQL\16\bin` à la variable d'environnement
   *Path* (Paramètres → *Variables d'environnement*).
4. Créer l'utilisateur et la base attendus par le projet. Ouvrir **pgAdmin** (ou
   `psql -U postgres`) et exécuter :

```sql
CREATE USER cuisine WITH PASSWORD 'change_me';
CREATE DATABASE cuisine_ensemble OWNER cuisine;
```

Vérifier :

```powershell
psql --version
```

---

## 7. Visual Studio Code *(éditeur recommandé)*

1. Télécharger : <https://code.visualstudio.com/>
2. Extensions utiles : **Python**, **Pylance**, **ESLint**, **Docker**,
   **WSL** (pour éditer dans l'environnement Linux).

---

# 🚀 Récupérer et lancer le projet

### Récupérer le code (commun aux deux options)

```powershell
git clone <url-du-depot> cuisine
cd cuisine
# (ou décompresser l'archive du projet puis : cd cuisine)
```

### Créer les fichiers de configuration

```powershell
Copy-Item .env.example .env
Copy-Item frontend\.env.example frontend\.env
```

### Générer une clé secrète JWT

Ouvrir `.env` (Bloc-notes ou VS Code) et remplacer `JWT_SECRET_KEY`. Pour générer
une clé aléatoire dans PowerShell :

```powershell
-join ((1..64) | ForEach-Object { '{0:x}' -f (Get-Random -Minimum 0 -Maximum 16) })
```

---

## ▶️ Option A — Démarrage avec Docker *(recommandé)*

```powershell
# 1) Construire et lancer la base + le backend + le frontend
docker compose up --build
```

Laisser ce terminal ouvert (logs). Dans un **second** terminal PowerShell, depuis
`cuisine` :

```powershell
# 2) Créer les tables (migrations) — une seule fois
docker compose exec backend alembic upgrade head

# 3) (Optionnel) Charger des données de démonstration
docker compose exec backend python seed.py
```

**Arrêter** : `Ctrl + C` dans le premier terminal, puis `docker compose down`
(ajouter `-v` pour effacer aussi les données).

---

## ▶️ Option B — Démarrage natif *(sans Docker)*

> Prérequis : Git + Node.js + Python + PostgreSQL installés (sections 3 à 6), et la
> base `cuisine_ensemble` + l'utilisateur `cuisine` créés (section 6).

### Backend (FastAPI)

```powershell
cd backend

# Créer la configuration locale du backend, avec la base en localhost
Copy-Item ..\.env.example .env
# Éditer backend\.env : mettre  POSTGRES_HOST=localhost  et la clé JWT générée

# Environnement virtuel + dépendances
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Créer les tables puis lancer l'API
alembic upgrade head
uvicorn app.main:app --reload
```

L'API tourne sur <http://localhost:8000>. **Laisser ce terminal ouvert.**

### Frontend (React)

Dans un **autre** terminal PowerShell :

```powershell
cd frontend
npm install
npm run dev
```

Le frontend tourne sur <http://localhost:5173>.

### (Optionnel) Données de démonstration

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
python seed.py
```

---

## 🌐 Accéder à l'application

| Service | URL |
|---|---|
| **Application (frontend)** | <http://localhost:5173> |
| **API** | <http://localhost:8000> |
| **Documentation interactive de l'API (Swagger)** | <http://localhost:8000/docs> |

Comptes de démonstration (si le seed a été lancé) — mot de passe commun
**`password123`** : `alice@demo.fr`, `bob@demo.fr`, `carla@demo.fr`,
`david@demo.fr`, `emma@demo.fr`, `farid@demo.fr`.

---

## ⚙️ Variables d'environnement

Définies dans `.env` (racine) — modèle dans `.env.example` :

| Variable | Rôle | Exemple |
|---|---|---|
| `POSTGRES_USER` | Utilisateur PostgreSQL | `cuisine` |
| `POSTGRES_PASSWORD` | Mot de passe PostgreSQL | `change_me` |
| `POSTGRES_DB` | Nom de la base | `cuisine_ensemble` |
| `POSTGRES_HOST` | Hôte de la base (`db` avec Docker, `localhost` en natif) | `db` |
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

**Avec Docker** (stack démarrée) :

```powershell
docker compose exec backend pip install -r requirements-dev.txt   # une fois
docker compose exec backend pytest
```

**En natif** (environnement virtuel activé, dans `backend/`) :

```powershell
pip install -r requirements-dev.txt
pytest
```

Résultat attendu : tous les tests au **vert** (`42 passed`).

```powershell
pytest -v                  # détail test par test
pytest tests/test_auth.py  # un seul fichier
```

> Pas (encore) de tests automatisés côté frontend ; l'interface se vérifie
> manuellement dans le navigateur.

---

## 🛠️ Commandes utiles (Docker)

```powershell
docker compose logs -f backend     # suivre les logs du backend
docker compose logs -f frontend    # suivre les logs du frontend
docker compose ps                  # état des conteneurs

docker compose exec backend alembic upgrade head     # appliquer les migrations
docker compose exec backend alembic history          # historique des migrations
docker compose exec backend alembic downgrade -1     # revenir une étape en arrière

docker compose exec db psql -U cuisine -d cuisine_ensemble   # accès à la base
```

---

## 🩺 Dépannage (erreurs Docker / WSL sur Windows)

Format : **symptôme** → solution.

### Docker Desktop ne démarre pas / « Docker Engine stopped »
- Vérifier que la **virtualisation** est activée dans le **BIOS/UEFI**
  (Intel *VT-x* / AMD *SVM*).
- Activer les fonctionnalités Windows nécessaires (PowerShell **administrateur**),
  puis redémarrer :

```powershell
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

### « WSL 2 requires an update to its kernel component »
```powershell
wsl --update
wsl --shutdown
```
Puis relancer Docker Desktop.

### `docker : The term 'docker' is not recognized…`
Docker Desktop n'est pas lancé (ou pas installé). Lancer **Docker Desktop**,
attendre **« Engine running »**, puis **rouvrir** PowerShell.

### `docker compose` non reconnu (ou `docker-compose` introuvable)
Docker Desktop récent fournit Compose **v2** intégré : utiliser `docker compose`
(avec un espace), pas `docker-compose`. Vérifier : `docker compose version`.

### « ports are not available » / « bind: address already in use » (5432, 8000 ou 5173)
Un autre programme occupe le port. Cas fréquent : un **PostgreSQL installé en
natif** occupe déjà le **5432**.
```powershell
netstat -ano | findstr :5432     # repérer le PID qui occupe le port
taskkill /PID <PID> /F           # libérer le port
```
Sinon, changer le port côté hôte dans `docker-compose.yml` (ex. `"5433:5432"`).

### Le backend plante au démarrage : `jwt_secret_key Field required` (ou variables vides)
Le fichier `.env` est absent ou incomplet :
```powershell
Copy-Item .env.example .env
# puis renseigner JWT_SECRET_KEY dans .env
```

### L'inscription échoue / `relation "users" does not exist`
Les tables n'ont pas été créées — lancer les migrations :
```powershell
docker compose exec backend alembic upgrade head
```

### Backend : « could not translate host name "db" » / connexion à la base refusée
La base n'est pas prête ou pas joignable. Vérifier `docker compose ps` (le service
**db** doit être *healthy*). En mode **natif**, mettre `POSTGRES_HOST=localhost`
dans `backend\.env`.

### Le rechargement à chaud (hot reload) ne réagit pas
Sous Windows, placer le projet dans le **système de fichiers WSL**
(ex. `\\wsl$\Ubuntu\home\<vous>\cuisine`) améliore nettement la détection des
changements. En dernier recours : `docker compose restart frontend`.

### Modifs frontend invisibles / erreurs de modules après ajout d'une dépendance npm
Le volume `node_modules` est en cache :
```powershell
docker compose exec frontend npm install
docker compose restart frontend
# si besoin : docker compose build --no-cache frontend
```

### Build lent ou qui échoue (espace disque / cache corrompu)
```powershell
docker system prune -af     # supprime images/conteneurs inutilisés (libère de l'espace)
```

### WSL / Docker consomme trop de mémoire
Créer le fichier `C:\Users\<vous>\.wslconfig` :
```ini
[wsl2]
memory=4GB
processors=2
```
Puis : `wsl --shutdown` (Docker Desktop redémarrera l'environnement).

### Comportements bizarres liés aux fins de ligne (CRLF)
S'assurer d'avoir configuré Git :
```powershell
git config --global core.autocrlf input
```

### Tout réinitialiser proprement (« repartir de zéro »)
```powershell
docker compose down -v          # supprime conteneurs ET données de la base
docker compose up --build       # reconstruit et relance tout
docker compose exec backend alembic upgrade head
docker compose exec backend python seed.py   # (optionnel) jeu de démonstration
```

---

## 📖 Aller plus loin

- **Documentation technique détaillée** (architecture, choix techniques, étape par
  étape) : [`docs/DOCUMENTATION_TECHNIQUE.md`](docs/DOCUMENTATION_TECHNIQUE.md).
- **Mise en production HTTPS** (reverse proxy) : exemple commenté dans
  [`deploy/nginx.https.example.conf`](deploy/nginx.https.example.conf).
