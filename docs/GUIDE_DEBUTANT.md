# 🍲 CuisineEnsemble — Le guide du débutant (de zéro à tout comprendre)

> Ce document s'adresse à une personne qui **part de zéro**. On n'y suppose
> aucune connaissance préalable en programmation web. On explique d'abord les
> **idées de base**, puis **chaque technologie** utilisée dans le projet, puis
> **chaque fichier de code**, ligne par ligne quand c'est utile.
>
> Prenez votre temps : lisez dans l'ordre. Chaque section s'appuie sur la
> précédente.

---

## Table des matières

1. [À quoi sert l'application ?](#1-à-quoi-sert-lapplication-)
2. [Les grandes idées du web (à lire absolument)](#2-les-grandes-idées-du-web-à-lire-absolument)
3. [Vue d'ensemble : comment le projet est organisé](#3-vue-densemble--comment-le-projet-est-organisé)
4. [Les technologies, une par une](#4-les-technologies-une-par-une)
5. [Le backend (le « cerveau ») expliqué fichier par fichier](#5-le-backend-le--cerveau--expliqué-fichier-par-fichier)
6. [Le frontend (ce que l'on voit) expliqué fichier par fichier](#6-le-frontend-ce-que-lon-voit-expliqué-fichier-par-fichier)
7. [Docker : tout faire tourner sans rien installer](#7-docker--tout-faire-tourner-sans-rien-installer)
8. [Scénarios complets : « que se passe-t-il quand… »](#8-scénarios-complets--que-se-passe-t-il-quand)
9. [Glossaire](#9-glossaire)

---

## 1. À quoi sert l'application ?

**CuisineEnsemble** est une plateforme de **repas partagés de quartier**.

- Un habitant **cuisinier** propose un repas (titre, date, lieu, prix, nombre de
  places).
- D'autres habitants, les **convives**, s'y inscrivent.
- L'application calcule **combien chacun doit payer** (mais **aucun argent
  réel** ne circule : on affiche seulement les montants).
- Chaque repas a un **chat de groupe en temps réel**.
- Les repas sont affichés sur une **carte**.
- Après le repas, les participants peuvent **se noter** mutuellement, ce qui
  crée une **réputation** sur chaque profil.

C'est ce qu'on appelle une **application web full-stack** : il y a une partie
visible dans le navigateur (le *frontend*) et une partie cachée sur un serveur
(le *backend*) qui stocke et gère les données.

---

## 2. Les grandes idées du web (à lire absolument)

Avant de parler de code, il faut comprendre **5 concepts**. Tout le reste en
découle.

### 2.1 Client et serveur

Quand vous utilisez un site, deux ordinateurs discutent :

- Le **client** : votre navigateur (Chrome, Firefox…). Il **affiche** les pages
  et **demande** des informations.
- Le **serveur** : un ordinateur distant qui **détient les données** et
  **répond** aux demandes.

> Analogie : au restaurant, **vous** êtes le client, le **serveur** apporte les
> plats depuis la **cuisine**. Ici, la « cuisine » sera la **base de données**.

### 2.2 Le frontend et le backend

- Le **frontend** (« devant ») = tout ce qui s'exécute dans le navigateur :
  boutons, formulaires, cartes, couleurs. Dans ce projet, c'est fait avec
  **React**.
- Le **backend** (« derrière ») = le programme sur le serveur qui reçoit les
  demandes, applique les **règles** (ex. « un repas complet n'accepte plus
  d'inscrits »), et parle à la base de données. Ici, c'est fait avec **Python +
  FastAPI**.

### 2.3 La base de données

C'est l'endroit où les informations sont **rangées durablement** : les
utilisateurs, les repas, les messages… Même si on éteint le serveur, les données
restent. Ici, on utilise **PostgreSQL**.

Une base de données « relationnelle » comme PostgreSQL range les données dans des
**tables**, comme des feuilles de tableur :

| id | nom   | email          |
|----|-------|----------------|
| 1  | Alice | alice@demo.fr  |
| 2  | Bob   | bob@demo.fr    |

Chaque ligne est un enregistrement ; chaque colonne est une information.

### 2.4 HTTP et les API

Le client et le serveur se parlent avec un **langage commun** : le protocole
**HTTP**. Une conversation HTTP, c'est une **requête** (la question) et une
**réponse**.

Une requête HTTP a principalement :

- une **méthode** (le type d'action) :
  - `GET` = « donne-moi » (lire),
  - `POST` = « crée ça » (ajouter),
  - `PUT` = « modifie ça » (mettre à jour),
  - `DELETE` = « supprime ça ».
- une **URL** (l'adresse de la ressource), ex. `/meals/3`,
- parfois un **corps** (les données envoyées, au format **JSON**),
- des **en-têtes** (headers), des infos techniques (ex. le jeton de connexion).

La réponse a un **code de statut** :

- `200` / `201` = succès,
- `400` = mauvaise demande, `401` = pas authentifié, `403` = interdit,
  `404` = introuvable, `409` = conflit (ex. déjà inscrit),
- `500` = erreur du serveur.

Une **API** (Application Programming Interface) est l'**ensemble des URL** que le
serveur sait traiter. C'est le « menu » des actions possibles. Notre backend
expose par exemple `POST /auth/login`, `GET /meals`, `POST /meals/3/register`…

### 2.5 JSON : le format d'échange

Les données voyagent au format **JSON**, un texte lisible aussi bien par
l'humain que par la machine. Exemple d'un repas en JSON :

```json
{
  "id": 3,
  "titre": "Couscous royal",
  "prix_par_personne": 12.5,
  "nombre_max_convives": 6
}
```

C'est juste des **paires « clé : valeur »** entre accolades. Le frontend et le
backend s'échangent en permanence du JSON.

> ✅ **Si vous retenez une seule chose :** le frontend **demande** (requête
> HTTP), le backend **répond** (en JSON) après avoir consulté la **base de
> données**. Tout le projet n'est qu'une déclinaison de ce va-et-vient.

---

## 3. Vue d'ensemble : comment le projet est organisé

Voici les trois « briques » qui tournent en même temps :

```
   NAVIGATEUR (vous)                SERVEUR
 ┌──────────────────┐        ┌───────────────────────┐      ┌──────────────┐
 │   FRONTEND        │  HTTP  │   BACKEND             │ SQL  │   BASE DE     │
 │   React + Vite    │ <────> │   Python + FastAPI    │<───> │   DONNÉES     │
 │   (port 5173)     │  JSON  │   (port 8000)         │      │  PostgreSQL   │
 │                   │        │                       │      │  (port 5432)  │
 │   + carte Leaflet │  WS    │   + WebSocket (chat)  │      └──────────────┘
 └──────────────────┘ <────> └───────────────────────┘
```

- **HTTP/JSON** : pour la plupart des échanges (connexion, repas, notes…).
- **WS (WebSocket)** : un canal spécial **temps réel** pour le **chat**.
- **SQL** : le langage que le backend utilise pour parler à PostgreSQL (mais on
  ne l'écrit presque jamais à la main grâce à un outil appelé **ORM**, voir plus
  bas).

Et l'arborescence des dossiers :

```
cuisine/
├── docker-compose.yml     # Lance les 3 briques ensemble (base + backend + frontend)
├── .env                   # Les secrets et réglages (mots de passe, clés…)
│
├── backend/               # LE CERVEAU (Python / FastAPI)
│   ├── app/
│   │   ├── main.py        # Point de départ de l'API
│   │   ├── config.py      # Lecture des réglages
│   │   ├── database.py    # Connexion à PostgreSQL
│   │   ├── security.py    # Mots de passe + jetons JWT
│   │   ├── dependencies.py# « Es-tu bien connecté ? »
│   │   ├── models/        # Les TABLES de la base (en objets Python)
│   │   ├── schemas/       # La FORME des données échangées + validation
│   │   └── routers/       # Les ROUTES de l'API (auth, repas, chat, notes…)
│   ├── alembic/           # Historique des changements de la base (migrations)
│   ├── tests/             # Tests automatisés
│   └── seed.py            # Remplit la base avec des données de démo
│
└── frontend/              # CE QUE L'ON VOIT (React)
    └── src/
        ├── main.jsx       # Point de départ du frontend
        ├── App.jsx        # Les pages et leurs adresses (routes)
        ├── api/client.js  # Outil pour appeler le backend
        ├── context/       # Mémoire « suis-je connecté ? » partagée
        ├── pages/         # Une page = un écran (liste, détail, carte…)
        └── components/    # Briques réutilisables (chat, badge, carte…)
```

---

## 4. Les technologies, une par une

On décrit ici **chaque outil**, **pourquoi** il existe et **comment** ce projet
l'utilise.

### 4.1 Côté backend (le serveur)

#### Python
Un **langage de programmation** réputé pour sa lisibilité. C'est le langage du
backend. On y écrit la logique : « qui peut s'inscrire ? », « combien chacun
paie ? », etc.

#### FastAPI
Un **framework web** pour Python. Un « framework » est une boîte à outils qui
fournit déjà tout le travail répétitif (recevoir une requête HTTP, lire le JSON,
renvoyer une réponse…). FastAPI permet d'écrire une **API** très rapidement, et
il **génère automatiquement une documentation interactive** (visible sur
`http://localhost:8000/docs`). On l'a choisi car il est moderne, rapide, et il
**vérifie automatiquement les données** reçues grâce à Pydantic.

#### Uvicorn
Le **serveur** qui **exécute** réellement l'application FastAPI et écoute les
requêtes sur le port 8000. FastAPI **décrit** l'application ; Uvicorn la **fait
tourner**. (On dit que c'est un « serveur ASGI ».)

#### PostgreSQL
Le **système de base de données** relationnelle. Il stocke les tables (users,
meals, registrations, messages, ratings) et garantit l'**intégrité** des données
(ex. impossible d'avoir deux comptes avec le même email).

#### SQLAlchemy (l'ORM)
**SQL** est le langage des bases de données. Plutôt que d'écrire du SQL à la
main, on utilise un **ORM** (*Object-Relational Mapping*). L'idée : on
manipule des **objets Python** (`user.nom`, `meal.titre`) et l'ORM **traduit**
automatiquement en SQL. Une **classe** Python correspond à une **table** ; un
**objet** correspond à une **ligne**.

> Sans ORM : `INSERT INTO users (nom, email) VALUES ('Alice', '...')`.
> Avec l'ORM : `db.add(User(nom="Alice", email="..."))`.

#### Alembic
Les besoins évoluent : on ajoute une colonne, une table… Alembic gère ces
**migrations**, c'est-à-dire l'**historique des changements** de la structure de
la base. Chaque modification est un petit fichier ; `alembic upgrade head`
applique tous les changements dans l'ordre. Cela permet à tous les
développeurs (et au serveur de production) d'avoir **exactement la même
structure** de base.

#### Pydantic (et pydantic-settings)
**Pydantic** valide et structure les données. On définit des **schémas** (la
forme attendue : « un email doit être un email valide », « le prix ≥ 0 »). Si la
donnée reçue ne respecte pas le schéma, FastAPI renvoie automatiquement une
erreur claire. **pydantic-settings** fait la même chose pour la **configuration**
(lire les variables d'environnement et vérifier qu'elles existent).

#### JWT (PyJWT)
**JWT** = *JSON Web Token*. C'est un **jeton** (une longue chaîne de caractères)
remis à l'utilisateur au moment de la connexion. À chaque requête suivante, le
navigateur renvoie ce jeton pour **prouver son identité**, sans que le serveur
ait besoin de mémoriser les connexions (on dit que c'est **« stateless »**, sans
état). Le jeton est **signé** avec une clé secrète : impossible de le falsifier.

#### bcrypt
Un algorithme pour **hacher** les mots de passe. **Hacher**, c'est transformer
le mot de passe en une empreinte **irréversible**. On ne stocke **jamais** le
mot de passe en clair : si la base est volée, les mots de passe restent
protégés. bcrypt ajoute un **« sel »** (donnée aléatoire) et est
**volontairement lent** pour décourager les attaques par essais massifs.

#### Docker
Un outil qui **emballe** une application avec tout ce dont elle a besoin (Python,
les bibliothèques, etc.) dans un **conteneur** : une sorte de mini-ordinateur
isolé. Avantage : « ça marche chez moi » devient « ça marche partout », car
l'environnement est identique. **Docker Compose** orchestre **plusieurs**
conteneurs ensemble (ici : base + backend + frontend) avec une seule commande.

### 4.2 Côté frontend (le navigateur)

#### JavaScript
Le **langage du navigateur**. Tout ce qui est interactif sur une page web
(cliquer, taper, afficher dynamiquement) passe par JavaScript. React est écrit
en JavaScript.

#### React
Une **bibliothèque** pour construire des interfaces. Idée clé : on découpe
l'écran en **composants** (petits morceaux réutilisables : une barre de nav, une
carte de repas, un chat…). Chaque composant a un **état** (`state`) : des données
qui, lorsqu'elles changent, **ré-affichent** automatiquement la partie concernée
de l'écran. Plus besoin de manipuler la page « à la main ».

#### JSX
La **syntaxe** utilisée dans React : du HTML écrit **à l'intérieur** du
JavaScript. Quand vous voyez `<button>Envoyer</button>` dans un fichier `.jsx`,
c'est du JSX. Il est ensuite transformé en vrai HTML par l'outil de build.

#### Vite
L'**outil de développement et de construction** du frontend. Pendant le
développement, il lance un serveur avec **rechargement instantané** (vous
modifiez le code, la page se met à jour toute seule). Pour la mise en
production, il **construit** des fichiers optimisés. C'est l'équivalent
d'Uvicorn, mais pour le frontend.

#### React Router
Gère la **navigation** entre « pages » sans recharger tout le site. Il associe
une **URL** (`/meals`, `/map`, `/meals/3`) à un **composant** à afficher. On
parle d'application **« single page »** (SPA) : une seule page HTML, dont le
contenu change selon l'URL.

#### Axios
Une bibliothèque pour **envoyer des requêtes HTTP** au backend depuis le
navigateur. Elle simplifie l'envoi de JSON et la lecture des réponses. On
l'utilise pour appeler l'API (`api.get('/meals')`, `api.post('/auth/login', …)`).

#### Bootstrap
Une bibliothèque **CSS** (mise en forme) toute prête : grilles, boutons, cartes,
formulaires… Plutôt que de tout styliser soi-même, on applique des **classes**
(`btn btn-primary`, `card`, `row`…) et c'est joliment présenté. Un fichier
`theme.css` ajoute par-dessus la touche personnelle du projet.

#### Leaflet et React-Leaflet
**Leaflet** est une bibliothèque de **cartes interactives**. **React-Leaflet**
permet de l'utiliser facilement dans React (avec des composants `<MapContainer>`,
`<Marker>`…). Le **fond de carte** vient d'**OpenStreetMap**, gratuit et sans clé
d'API.

#### WebSocket
HTTP fonctionne en « question → réponse » : le client demande, le serveur répond,
puis la connexion se ferme. Pour un **chat en temps réel**, ça ne suffit pas : on
veut que le serveur puisse **pousser** un message dès qu'il arrive. Le
**WebSocket** ouvre un **canal permanent** dans les deux sens entre le navigateur
et le serveur. C'est ce qui permet de voir les messages apparaître instantanément.

#### PWA (Progressive Web App)
Une technologie qui rend l'application **installable** sur téléphone (icône sur
l'écran d'accueil, ouverture en plein écran comme une vraie app). C'est le
plugin `vite-plugin-pwa` qui s'en charge en générant un **manifeste** et un
**service worker** (un petit programme qui tourne en arrière-plan dans le
navigateur).

---

## 5. Le backend (le « cerveau ») expliqué fichier par fichier

> Rappel de la logique : une **requête** arrive → un **routeur** la reçoit → il
> vérifie l'**identité** (JWT) → il valide les **données** (schémas Pydantic) →
> il lit/écrit dans la **base** (modèles SQLAlchemy) → il **renvoie** du JSON.

### 5.1 `config.py` — les réglages

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "db"
    postgres_port: int = 5432

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
```

**À quoi ça sert ?** Centraliser tous les **réglages** et **secrets**, sans
jamais les écrire « en dur » dans le code.

- `BaseSettings` (de pydantic-settings) lit automatiquement les **variables
  d'environnement** (fournies par Docker ou par le fichier `.env`).
- Chaque ligne comme `postgres_user: str` déclare un réglage et son **type**. Si
  une variable obligatoire manque, l'application **refuse de démarrer** avec un
  message clair (mieux qu'un bug mystérieux plus tard).
- Les valeurs avec un `=` (ex. `postgres_port: int = 5432`) ont une **valeur par
  défaut**.

```python
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )
```

Cette **propriété** assemble l'**adresse de connexion** à la base à partir des
réglages. Format : `postgresql+psycopg2://utilisateur:motdepasse@hôte:port/base`.
On l'utilisera pour se connecter à PostgreSQL.

> **Pourquoi des variables d'environnement ?** Pour ne **jamais** mettre de mot
> de passe dans le code (donc jamais sur GitHub), et pour pouvoir changer les
> réglages **sans modifier le code** (dev, test, production).

### 5.2 `database.py` — la connexion à la base

```python
engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

Trois objets essentiels de SQLAlchemy :

- **`engine`** : le « moteur » qui parle réellement à PostgreSQL.
  `pool_pre_ping=True` vérifie que la connexion est vivante avant de l'utiliser.
- **`SessionLocal`** : une **fabrique de sessions**. Une **session** est une
  « conversation » avec la base le temps d'une requête (on y ajoute, lit,
  supprime, puis on **valide** avec `commit`).
- **`Base`** : la classe **parente** dont **tous les modèles** hériteront. C'est
  elle qui sait quelles tables existent.

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

`get_db` est une **dépendance** FastAPI : à chaque requête, elle **ouvre** une
session, la **fournit** au code de la route (`yield`), puis la **referme**
toujours (`finally`). Ainsi on ne laisse jamais traîner de connexion ouverte.

### 5.3 `security.py` — mots de passe et jetons

**Partie mots de passe :**

```python
def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify_password(plain_password, hashed_password) -> bool:
    return bcrypt.checkpw(plain_password.encode(...), hashed_password.encode(...))
```

- `hash_password` transforme le mot de passe en **empreinte** (avec un sel
  aléatoire via `gensalt()`). C'est ce qu'on stocke en base.
- `verify_password` vérifie, à la connexion, qu'un mot de passe tapé correspond à
  l'empreinte stockée. On ne « déchiffre » jamais : on **recompare**.

**Partie JWT :**

```python
def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)
```

- À la connexion, on **crée un jeton** contenant `sub` (le *subject* = l'id de
  l'utilisateur) et `exp` (la date d'**expiration**).
- `jwt.encode(...)` le **signe** avec la clé secrète : personne ne peut le
  fabriquer ou le modifier sans la clé.

```python
def decode_access_token(token: str) -> dict:
    return jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
```

- `decode_access_token` **vérifie la signature et l'expiration**. Si le jeton est
  faux ou périmé, une exception est levée (et l'accès sera refusé).

### 5.4 `dependencies.py` — « es-tu bien connecté ? »

```python
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token=Depends(oauth2_scheme), db=Depends(get_db)) -> User:
    credentials_exception = HTTPException(status_code=401, detail="Jeton invalide ou expiré", ...)
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user
```

C'est le **gardien** de l'API. `get_current_user` :

1. récupère le jeton dans l'en-tête `Authorization: Bearer <jeton>` ;
2. le **décode** et le **vérifie** ;
3. retrouve l'**utilisateur** correspondant en base ;
4. le **renvoie** — ou lève une erreur `401` si quoi que ce soit cloche.

**Le point génial :** toute route qui écrit
`current_user: User = Depends(get_current_user)` devient **automatiquement
protégée**. Sans jeton valide, le code de la route ne s'exécute **même pas**.

### 5.5 Les modèles (`app/models/`) — les tables de la base

Un **modèle** = une **classe Python** qui décrit une **table**. Chaque
`Column(...)` est une **colonne**.

#### `user.py` — la table `users`

```python
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    contraintes_alimentaires = Column(ARRAY(String), nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
```

- `id ... primary_key=True` : la **clé primaire**, un numéro **unique** par
  ligne. C'est l'identifiant de l'utilisateur.
- `nullable=False` : le champ est **obligatoire**.
- `email ... unique=True` : **interdit** deux comptes avec le même email.
- `index=True` : crée un **index**, une sorte de table des matières qui
  **accélère** les recherches sur cette colonne.
- `hashed_password` : on stocke **l'empreinte**, jamais le mot de passe en clair.
- `ARRAY(String)` : une colonne qui contient **une liste** (ex.
  `["végétarien", "sans gluten"]`) — une particularité bien pratique de
  PostgreSQL.

Ensuite viennent les **relations** : elles décrivent les **liens** avec les
autres tables.

```python
    meals_cuisines = relationship("Meal", back_populates="cuisinier", cascade="all, delete-orphan")
    inscriptions   = relationship("Registration", back_populates="convive", cascade="all, delete-orphan")
    ...
    notes_donnees  = relationship("Rating", foreign_keys="Rating.noteur_id", back_populates="noteur", ...)
    notes_recues   = relationship("Rating", foreign_keys="Rating.note_id",  back_populates="note", ...)
```

- `relationship(...)` permet d'écrire `user.meals_cuisines` pour obtenir **tous
  les repas** qu'un utilisateur a créés — sans écrire de SQL.
- `back_populates` relie les deux côtés du lien (depuis le repas, on retrouve son
  cuisinier).
- `cascade="all, delete-orphan"` : si on **supprime** un utilisateur, ses repas,
  inscriptions, messages et notes sont **supprimés automatiquement** (pas de
  données orphelines).
- `foreign_keys=...` : comme un utilisateur peut être **noteur** *ou* **noté**, il
  y a **deux** liens vers la même table ; on précise lequel est lequel.

#### `meal.py` — la table `meals` (les repas)

```python
class Meal(Base):
    __tablename__ = "meals"
    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String(200), nullable=False)
    date_heure = Column(DateTime(timezone=True), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    prix_par_personne = Column(Numeric(10, 2), nullable=False)
    nombre_max_convives = Column(Integer, nullable=False)
    ...
    cuisinier_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    cuisinier = relationship("User", back_populates="meals_cuisines")
```

- `DateTime(timezone=True)` : on stocke la date **avec le fuseau horaire** (bonne
  pratique pour éviter les confusions d'heure).
- `Numeric(10, 2)` : un type **exact** pour l'argent (2 décimales). On évite les
  `Float` pour l'argent car ils provoquent de petites erreurs d'arrondi.
- **`cuisinier_id = Column(..., ForeignKey("users.id"))`** : c'est une **clé
  étrangère**. Elle **pointe** vers l'`id` d'un utilisateur : c'est ainsi qu'on
  sait **qui** a créé le repas. C'est le cœur d'une base **relationnelle** : les
  tables sont **reliées** entre elles par ces clés.

#### `registration.py` — la table `registrations` (les inscriptions)

```python
class Registration(Base):
    __tablename__ = "registrations"
    id = Column(Integer, primary_key=True, index=True)
    convive_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id   = Column(Integer, ForeignKey("meals.id"), nullable=False)
    statut = Column(String(20), nullable=False, default="en_attente")
    ...
    __table_args__ = (
        UniqueConstraint("convive_id", "repas_id", name="uq_inscription_convive_repas"),
    )
```

C'est une **table d'association** : elle relie un **convive** (user) à un
**repas** (meal). Chaque ligne signifie « cette personne participe à ce repas ».

- La `UniqueConstraint` sur le couple `(convive_id, repas_id)` garantit qu'**on
  ne peut pas s'inscrire deux fois** au même repas — la **base elle-même**
  l'interdit, en plus de la vérification dans le code.

> **Pourquoi une table séparée ?** Un repas a plusieurs convives, et un convive
> participe à plusieurs repas : c'est une relation **« plusieurs-à-plusieurs »**.
> On la matérialise toujours par une table intermédiaire.

#### `message.py` — la table `messages` (le chat)

```python
class Message(Base):
    __tablename__ = "messages"
    contenu = Column(Text, nullable=False)
    horodatage = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    auteur_id = Column(Integer, ForeignKey("users.id"))
    repas_id  = Column(Integer, ForeignKey("meals.id"))
```

- `Text` : un texte de **longueur libre** (contrairement à `String(100)` qui est
  limité).
- `server_default=func.now()` : c'est la **base de données** qui remplit
  automatiquement la date/heure au moment de l'insertion.
- Deux clés étrangères : l'**auteur** du message et le **repas** concerné.

#### `rating.py` — la table `ratings` (les notes)

```python
class Rating(Base):
    __tablename__ = "ratings"
    valeur = Column(Integer, nullable=False)
    commentaire = Column(Text, nullable=True)
    noteur_id = Column(Integer, ForeignKey("users.id"))   # qui donne la note
    note_id   = Column(Integer, ForeignKey("users.id"))   # qui la reçoit
    repas_id  = Column(Integer, ForeignKey("meals.id"))
    ...
    __table_args__ = (
        CheckConstraint("valeur >= 1 AND valeur <= 5", name="ck_rating_valeur_1_5"),
        UniqueConstraint("noteur_id", "note_id", "repas_id", name="uq_rating_noteur_note_repas"),
    )
```

- Une note relie **deux utilisateurs** (le noteur et le noté) dans le cadre d'un
  repas.
- `CheckConstraint("valeur >= 1 AND valeur <= 5")` : la base **refuse** toute
  note hors de l'intervalle 1–5. C'est une **règle d'intégrité** garantie au plus
  bas niveau.
- `UniqueConstraint(noteur_id, note_id, repas_id)` : **une seule note** par
  couple (noteur, noté) et par repas — pas de doublon.

#### `models/__init__.py` — le rassembleur

Ce fichier **importe tous les modèles**. Importer ce paquet suffit à
**enregistrer** toutes les tables sur `Base.metadata`. C'est indispensable pour
qu'Alembic « voie » les tables et puisse générer les migrations.

### 5.6 Les schémas (`app/schemas/`) — la forme des échanges

> **Modèle ≠ Schéma.** Un **modèle** décrit une **table** (le stockage). Un
> **schéma** Pydantic décrit la **forme des données échangées avec l'extérieur**
> (le contrat de l'API) et les **valide**. On sépare **entrée** (ce que le client
> envoie) et **sortie** (ce qu'on lui renvoie).

#### `user.py`

```python
class UserCreate(BaseModel):                 # ENTRÉE : inscription
    nom: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    contraintes_alimentaires: Optional[List[str]] = None
    ...

class UserRead(BaseModel):                   # SORTIE : on ne renvoie JAMAIS le mot de passe
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str
    email: EmailStr
    ...

class Token(BaseModel):                       # SORTIE : le jeton après connexion
    access_token: str
    token_type: str = "bearer"
```

- `Field(min_length=8, ...)` : **règles de validation** automatiques. Un mot de
  passe trop court est refusé **avant même** d'atteindre votre code.
- `EmailStr` : vérifie que c'est une **adresse email valide**.
- `UserRead` ne contient **pas** de mot de passe : impossible de le divulguer par
  accident. C'est pourquoi on a deux schémas distincts.
- `from_attributes=True` : autorise à **construire** ce schéma directement à
  partir d'un objet SQLAlchemy (en lisant ses attributs).

#### `meal.py`

On y trouve la même séparation :

- `MealCreate` / `MealUpdate` (entrée). Dans `MealUpdate`, **tous les champs sont
  optionnels** : on ne met à jour que ceux qui sont fournis (mise à jour
  **partielle**).
- `MealRead` (sortie résumée), `MealListItem` (résumé **enrichi** de
  `est_cuisinier`, `est_inscrit`, `complet`…), `MealDetail` (vue complète avec la
  répartition et la liste des convives).
- `Repartition` : le résultat du **calcul des coûts** (prix par personne, nombre
  d'inscrits, coût total, contribution par convive).

> Remarquez `Field(ge=0)` (« greater or equal », ≥ 0) pour le prix et
> `Field(ge=1)` pour le nombre de places : la validation empêche les valeurs
> absurdes.

#### `rating.py` et `message.py`

Mêmes principes : des petites classes décrivant exactement ce qui entre et ce qui
sort (par ex. `RatingCreate` avec `valeur: int = Field(ge=1, le=5)` = entre 1 et
5). `Reputation` et `UserProfile` décrivent la **réputation** (note moyenne +
nombre d'avis) renvoyée pour un profil.

### 5.7 Les routeurs (`app/routers/`) — les routes de l'API

Un **routeur** regroupe des routes par thème. Une **route** associe une
**méthode + URL** à une **fonction** Python.

#### `auth.py` — inscription / connexion / profil

```python
@router.post("/register", response_model=UserRead, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Un compte existe déjà avec cet email")
    user = User(
        nom=payload.nom, email=payload.email,
        hashed_password=hash_password(payload.password),  # hachage bcrypt
        ...
    )
    db.add(user); db.commit(); db.refresh(user)
    return user
```

Décortiquons cette route, elle est représentative de **toutes** les autres :

- `@router.post("/register")` : ce **décorateur** dit « quand un `POST` arrive sur
  `/auth/register`, exécute cette fonction ».
- `payload: UserCreate` : FastAPI **lit le JSON** envoyé et le **valide** contre
  le schéma `UserCreate`. Si c'est invalide → erreur `422` automatique.
- `db: Session = Depends(get_db)` : FastAPI **fournit** une session de base de
  données (l'injection de dépendance vue plus haut).
- On **vérifie l'unicité** de l'email, on **hache** le mot de passe, puis :
  - `db.add(user)` : prépare l'insertion,
  - `db.commit()` : **valide** réellement en base,
  - `db.refresh(user)` : récupère les valeurs générées (comme l'`id`).
- `response_model=UserRead` : la réponse est **filtrée** par le schéma `UserRead`
  → le hash du mot de passe **n'est jamais renvoyé**.

```python
@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db=Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")
    access_token = create_access_token(subject=str(user.id))
    return Token(access_token=access_token)
```

- On cherche l'utilisateur par email, on **vérifie le mot de passe**.
- **Détail de sécurité :** le message d'erreur est **le même** que l'email
  existe ou non → on ne révèle pas quels emails sont enregistrés.
- Si tout est bon : on **crée un jeton JWT** et on le renvoie.

```python
@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user
```

- Route **protégée** (grâce à `Depends(get_current_user)`). Elle renvoie le
  profil de l'utilisateur **connecté**. Le frontend l'appelle pour savoir « qui
  suis-je ? » après une connexion.

#### `meals.py` — le cœur métier (repas + inscriptions + coûts)

C'est le fichier le plus riche. **Toutes** ses routes sont protégées par JWT.

Deux **fonctions utilitaires** d'abord :

```python
def _get_meal_or_404(meal_id, db) -> Meal:
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(status_code=404, detail="Repas introuvable")
    return meal
```

Évite de répéter partout « si le repas n'existe pas, erreur 404 ».

```python
def _build_detail(meal: Meal) -> MealDetail:
    nombre_inscrits = len(meal.inscriptions)
    places_restantes = meal.nombre_max_convives - nombre_inscrits
    prix = float(meal.prix_par_personne)
    cout_total = round(prix * nombre_inscrits, 2)
    repartition = Repartition(
        prix_par_personne=prix,
        nombre_inscrits=nombre_inscrits,
        places_restantes=places_restantes,
        cout_total=cout_total,
        contribution_par_convive=prix,
    )
    return MealDetail(..., repartition=repartition, convives=[...])
```

C'est ici qu'a lieu le **calcul de la répartition des coûts** :

- chaque convive paie le **prix par personne** fixé par le cuisinier ;
- le **coût total** = prix × nombre d'inscrits ;
- le résultat **dépend du nombre d'inscrits du moment** (calculé « à la volée »,
  rien n'est stocké). **Aucun paiement réel** n'est effectué : on **affiche** des
  montants.

Les routes (CRUD = *Create, Read, Update, Delete*) :

```python
@router.post("", response_model=MealRead, status_code=201)
def create_meal(payload: MealCreate, db=..., current_user=Depends(get_current_user)):
    meal = Meal(**payload.model_dump(), cuisinier_id=current_user.id)
    db.add(meal); db.commit(); db.refresh(meal)
    return meal
```

- `**payload.model_dump()` transforme le schéma validé en arguments du modèle.
- `cuisinier_id=current_user.id` : **l'auteur connecté devient le cuisinier**.

```python
@router.get("", response_model=List[MealListItem])
def list_meals(db=..., current_user=...):
    meals = db.query(Meal).order_by(Meal.date_heure).all()
    inscrit_ids = { r.repas_id for r in db.query(Registration)
                    .filter(Registration.convive_id == current_user.id).all() }
    items = []
    for m in meals:
        ...
        items.append(MealListItem(..., est_cuisinier=(m.cuisinier_id == current_user.id),
                                   est_inscrit=(m.id in inscrit_ids)))
    return items
```

- On liste tous les repas, **triés par date**.
- Astuce de performance : on récupère **en une seule requête** l'ensemble des
  repas où l'utilisateur est inscrit (`inscrit_ids`), pour ensuite calculer
  rapidement `est_inscrit` pour chacun.
- Chaque repas est **enrichi** : nombre d'inscrits, complet ou non, et si
  l'utilisateur en est le cuisinier / déjà inscrit (le frontend s'en sert pour
  les badges et les filtres).

```python
@router.put("/{meal_id}", response_model=MealRead)
def update_meal(meal_id, payload: MealUpdate, db=..., current_user=...):
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id != current_user.id:
        raise HTTPException(status_code=403, detail="Vous ne pouvez modifier que vos propres repas")
    data = payload.model_dump(exclude_unset=True)   # seulement les champs fournis
    if "nombre_max_convives" in data and data["nombre_max_convives"] < len(meal.inscriptions):
        raise HTTPException(status_code=400, detail="...inférieur au nombre d'inscrits actuels")
    for champ, valeur in data.items():
        setattr(meal, champ, valeur)
    db.commit(); db.refresh(meal)
    return meal
```

- **Autorisation** : seul le cuisinier peut modifier **son** repas (sinon `403`).
- `exclude_unset=True` : mise à jour **partielle** (on ne touche qu'aux champs
  envoyés).
- **Cas limite** géré : on ne peut pas fixer un maximum **inférieur** au nombre
  d'inscrits déjà présents.

Les routes d'**inscription** illustrent la **gestion des cas limites**, le vrai
travail d'un backend sérieux :

```python
@router.post("/{meal_id}/register", response_model=RegistrationRead, status_code=201)
def register_to_meal(meal_id, db=..., current_user=...):
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id == current_user.id:
        raise HTTPException(400, "Le cuisinier ne peut pas s'inscrire à son propre repas")
    deja_inscrit = db.query(Registration).filter(...).first()
    if deja_inscrit:
        raise HTTPException(409, "Vous êtes déjà inscrit à ce repas")
    if len(meal.inscriptions) >= meal.nombre_max_convives:
        raise HTTPException(409, "Ce repas est complet")
    inscription = Registration(convive_id=current_user.id, repas_id=meal_id, statut="confirmee")
    db.add(inscription); db.commit(); db.refresh(inscription)
    return inscription
```

Quatre situations sont traitées explicitement : repas inexistant (`404`),
cuisinier qui s'inscrit chez lui (`400`), double inscription (`409`), repas
complet (`409`). C'est ce niveau de soin qui fait la différence entre un
prototype et une vraie application.

#### `chat.py` — l'historique (REST) et le temps réel (WebSocket)

Deux mécanismes cohabitent.

**1) L'historique, via une route HTTP classique :**

```python
@router.get("/meals/{meal_id}/messages", response_model=list[MessageRead])
def get_history(meal_id, db=..., current_user=...):
    meal = db.get(Meal, meal_id)
    if meal is None: raise HTTPException(404, "Repas introuvable")
    if not is_participant(db, meal, current_user.id):
        raise HTTPException(403, "Réservé aux participants du repas")
    return db.query(Message).filter(Message.repas_id == meal_id).order_by(Message.horodatage).all()
```

À l'ouverture du chat, on **charge les anciens messages**. Accès réservé aux
**participants** (cuisinier + inscrits), via la fonction `is_participant`.

**2) Le temps réel, via WebSocket.** D'abord un petit gestionnaire de
« salles » :

```python
class ConnectionManager:
    def __init__(self):
        self.rooms: dict[int, list[WebSocket]] = {}      # une liste de connexions par repas
    async def connect(self, meal_id, websocket):
        self.rooms.setdefault(meal_id, []).append(websocket)
    def disconnect(self, meal_id, websocket): ...
    async def broadcast(self, meal_id, message):          # envoie à tous les connectés du repas
        for websocket in list(self.rooms.get(meal_id, [])):
            await websocket.send_json(message)
```

- `rooms` est un **dictionnaire** : à chaque `meal_id` correspond la liste des
  navigateurs connectés à ce chat. C'est une **« salle »** par repas.
- `broadcast` **diffuse** un message à **tous** les participants connectés.

Puis la route WebSocket elle-même :

```python
@router.websocket("/ws/meals/{meal_id}/chat")
async def chat(websocket, meal_id, token: str = ""):
    # 1) Authentifier AVANT d'accepter la connexion
    db = SessionLocal()
    try:
        user = None
        try:
            payload = decode_access_token(token)
            sub = payload.get("sub")
            if sub is not None:
                user = db.get(User, int(sub))
        except jwt.PyJWTError:
            user = None
        meal = db.get(Meal, meal_id)
        if user is None or meal is None or not is_participant(db, meal, user.id):
            await websocket.close(code=4403)   # refus
            return
        user_id, user_nom = user.id, user.nom
    finally:
        db.close()

    # 2) Accepter et rejoindre la salle
    await websocket.accept()
    await manager.connect(meal_id, websocket)
    try:
        while True:
            data = await websocket.receive_json()
            contenu = (data or {}).get("contenu", "").strip()
            if not contenu:
                continue
            # 3) Enregistrer le message en base
            db = SessionLocal()
            try:
                message = Message(contenu=contenu, auteur_id=user_id, repas_id=meal_id)
                db.add(message); db.commit(); db.refresh(message)
                charge = { "id": message.id, "contenu": message.contenu,
                           "horodatage": message.horodatage.isoformat(),
                           "auteur": {"id": user_id, "nom": user_nom} }
            finally:
                db.close()
            # 4) Diffuser à tous les participants connectés
            await manager.broadcast(meal_id, charge)
    except WebSocketDisconnect:
        manager.disconnect(meal_id, websocket)
```

Les 4 étapes :

1. **Authentification d'abord.** Le navigateur ne peut pas envoyer d'en-tête
   `Authorization` sur un WebSocket : on passe donc le jeton **dans l'URL**
   (`?token=...`). On le vérifie ; si invalide ou non-participant, on **ferme** la
   connexion (code `4403`).
2. **Acceptation** et **entrée dans la salle** du repas.
3. **Boucle infinie** : à chaque message reçu, on le **persiste** en base (pour
   l'historique).
4. **Diffusion** instantanée à **tous** les connectés du repas.

Quand l'utilisateur quitte la page, `WebSocketDisconnect` est levé et on le
**retire** de la salle.

> `async` / `await` : ces mots-clés permettent de gérer **plusieurs connexions
> simultanées** efficacement (pendant qu'on attend un message, le serveur peut
> s'occuper des autres). C'est l'**asynchronisme**.

#### `ratings.py` — les notations

La route `POST /meals/{id}/ratings` est un bel exemple de **règles métier en
cascade**. Avant d'enregistrer une note, on vérifie **6 conditions** :

1. le repas doit avoir **déjà eu lieu** (`date_heure` passée) ;
2. le noteur doit être un **participant** ;
3. on ne se **note pas soi-même** ;
4. la personne notée doit aussi avoir **participé** ;
5. **sens autorisé** : seulement cuisinier ⇄ convive (deux convives ne se notent
   pas entre eux) ;
6. **pas de doublon** (déjà garanti aussi par la contrainte d'unicité en base).

Chaque échec lève une `HTTPException` avec le bon code et un message clair. Ce
n'est qu'**après** ces 6 contrôles que la note est créée.

#### `users.py` — la réputation

```python
def _compute_reputation(db, user) -> dict:
    moyenne, nombre = db.query(func.avg(Rating.valeur), func.count(Rating.id)) \
                        .filter(Rating.note_id == user.id).one()
    return { "user_id": user.id, "nom": user.nom,
             "note_moyenne": round(float(moyenne), 2) if moyenne is not None else None,
             "nombre_avis": nombre }
```

- `func.avg(...)` et `func.count(...)` demandent à **PostgreSQL** de calculer
  directement la **moyenne** et le **nombre** d'avis reçus (`note_id == user.id`).
  C'est plus efficace que de tout ramener en Python pour compter.
- `GET /users/{id}/reputation` renvoie ce résumé ; `GET /users/{id}` renvoie en
  plus la **liste des avis reçus** (pour la page profil).

### 5.8 `main.py` — l'assemblage de l'API

```python
app = FastAPI(title="CuisineEnsemble API", version="0.1.0", ...)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)
```

- `app = FastAPI(...)` crée l'application. C'est l'objet que **Uvicorn** lance.
- **CORS** (*Cross-Origin Resource Sharing*) : par sécurité, un navigateur
  **bloque** par défaut les appels d'un site (origine `localhost:5173`) vers un
  autre (origine `localhost:8000`). Ce *middleware* **autorise explicitement**
  l'origine du frontend. Sans lui, le frontend ne pourrait pas appeler l'API.

```python
@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Permissions-Policy"] = "geolocation=(self), microphone=(), camera=()"
    return response
```

- Un **middleware** est un code qui s'exécute **autour de chaque requête**. Ici,
  on ajoute des **en-têtes de sécurité** recommandés (anti-« MIME sniffing »,
  anti-clickjacking…) à **toutes** les réponses.

```python
app.include_router(auth.router)
app.include_router(meals.router)
app.include_router(chat.router)
app.include_router(ratings.router)
app.include_router(users.router)

@app.get("/health")
def health():
    return {"status": "ok"}
```

- On **branche** tous les routeurs sur l'application.
- `/health` est une route de **santé** : elle répond `{"status": "ok"}` si le
  serveur tourne (utile pour la surveillance).

### 5.9 Alembic — `alembic/env.py` et les migrations

`env.py` indique à Alembic **où est la base** (via `settings.database_url`, donc
les variables d'environnement) et **quelles tables existent** (`target_metadata =
Base.metadata`, alimenté par l'import des modèles).

Les fichiers dans `alembic/versions/` sont les **migrations** : chacune décrit un
**changement** de structure (créer les tables, ajouter une contrainte…). La
commande `alembic upgrade head` **applique** toutes les migrations dans l'ordre,
pour amener n'importe quelle base à la **structure la plus récente**.

> Sans migrations, chaque développeur devrait recréer la base à la main et
> risquerait d'avoir une structure différente. Les migrations rendent l'évolution
> de la base **reproductible** et **versionnée** (comme le code).

### 5.10 `seed.py` — des données de démonstration

Ce script **remet à zéro** puis **remplit** la base avec des utilisateurs, des
repas (passés et futurs, à des coordonnées variées), des inscriptions et des
messages. Pratique pour tester l'application **sans tout saisir à la main**. Tous
les comptes de démo ont le mot de passe `password123`.

### 5.11 `conftest.py` et les tests

Les **tests automatisés** (avec **pytest**) vérifient que l'API se comporte
correctement, **sans intervention humaine**. `conftest.py` met en place :

- une **base de test dédiée** (`..._test`), distincte de la base de
  développement ;
- des **fixtures** : des « outils » réutilisables par les tests, comme
  `make_user` (crée un utilisateur et renvoie son jeton) ou `client` (un faux
  navigateur qui appelle l'API via `TestClient`).

Avant chaque test, le schéma est **recréé à neuf** puis **supprimé** après : les
tests sont **isolés** (aucun ne dépend d'un autre). Les fichiers
`tests/test_*.py` couvrent l'authentification, les repas/inscriptions, les
notations et le chat — cas **normaux** et cas **limites**.

---

## 6. Le frontend (ce que l'on voit) expliqué fichier par fichier

> Rappel React : l'interface est un **arbre de composants**. Chaque composant est
> une **fonction** qui **renvoie du JSX** (du HTML). Quand l'**état** (`state`)
> d'un composant change, React **ré-affiche** automatiquement ce qu'il faut.
>
> Deux outils React reviennent partout :
> - **`useState`** : crée une variable « réactive ». `const [x, setX] =
>   useState(0)` : `x` est la valeur, `setX` la modifie **et** déclenche le
>   ré-affichage.
> - **`useEffect`** : exécute du code à des moments précis (ex. « au chargement de
>   la page, va chercher les repas »).

### 6.1 `main.jsx` — le point de départ

```jsx
import 'bootstrap/dist/css/bootstrap.min.css'
import 'leaflet/dist/leaflet.css'
import './styles/theme.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <AuthProvider>
        <App />
      </AuthProvider>
    </BrowserRouter>
  </React.StrictMode>,
)
```

- On **importe les styles** une seule fois, globalement (Bootstrap, puis Leaflet,
  puis notre thème **par-dessus** pour le personnaliser).
- `createRoot(...).render(...)` **injecte** l'application React dans la balise
  `<div id="root">` du fichier `index.html`.
- Les composants sont **emboîtés** comme des poupées russes : `BrowserRouter`
  (active la navigation par URL) → `AuthProvider` (partage l'état de connexion) →
  `App` (le reste de l'app). Ce qui est « autour » est **disponible** pour ce qui
  est « à l'intérieur ».

### 6.2 `App.jsx` — la carte des pages (routes)

```jsx
export default function App() {
  return (
    <>
      <NavBar />
      <div className="container py-4">
        <Routes>
          <Route path="/" element={<Navigate to="/meals" replace />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/meals" element={<ProtectedRoute><MealList /></ProtectedRoute>} />
          <Route path="/map" element={<ProtectedRoute><MapPage /></ProtectedRoute>} />
          <Route path="/meals/new" element={<ProtectedRoute><MealCreate /></ProtectedRoute>} />
          <Route path="/meals/:id" element={<ProtectedRoute><MealDetail /></ProtectedRoute>} />
          <Route path="/users/:id" element={<ProtectedRoute><UserProfile /></ProtectedRoute>} />
        </Routes>
      </div>
    </>
  )
}
```

- La **barre de navigation** (`NavBar`) est affichée sur **toutes** les pages.
- `<Routes>` choisit **quel composant afficher** selon l'**URL** :
  - `/login`, `/register` sont **publiques** ;
  - les autres sont **enveloppées** dans `<ProtectedRoute>` : il faut être
    **connecté** pour y accéder.
- `/meals/:id` : le `:id` est un **paramètre** variable. `/meals/3` affiche le
  repas n° 3.

### 6.3 `context/AuthContext.jsx` — la mémoire « suis-je connecté ? »

Un **Context** React permet de **partager des données** entre plein de composants
sans les transmettre un par un. Ici, il partage l'**état d'authentification**.

```jsx
export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem('token'))
  const [user, setUser] = useState(null)

  const fetchMe = async () => {
    const res = await api.get('/auth/me')
    setUser(res.data)
  }

  useEffect(() => {
    if (token && !user) {
      fetchMe().catch(() => logout())
    }
  }, [token])
```

- `token` est lu au démarrage depuis le **`localStorage`** : un petit espace de
  stockage du navigateur qui **survit au rechargement** de la page. C'est
  pourquoi vous restez connecté même après avoir fermé l'onglet.
- `useEffect(..., [token])` : **dès qu'on a un token**, on appelle `/auth/me` pour
  récupérer le profil. Si ça échoue (token périmé), on **déconnecte**.

```jsx
  const login = async (email, password) => {
    const res = await api.post('/auth/login', { email, password })
    const newToken = res.data.access_token
    localStorage.setItem('token', newToken)
    setToken(newToken)
    await fetchMe()
  }

  const logout = () => {
    localStorage.removeItem('token'); setToken(null); setUser(null)
  }

  return (
    <AuthContext.Provider value={{ token, user, register, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() { return useContext(AuthContext) }
```

- `login` appelle l'API, **stocke** le jeton, met à jour l'état, et récupère le
  profil.
- `logout` **efface** tout.
- `value={{ ... }}` : ce qui est **partagé**. N'importe quel composant peut
  écrire `const { user, login, logout } = useAuth()` pour y accéder. C'est le
  **hook** `useAuth`.

### 6.4 `api/client.js` — l'outil pour appeler le backend

```jsx
const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const api = axios.create({ baseURL: apiUrl })

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api
```

- On crée **une instance Axios** partagée, avec l'URL de l'API (lue dans une
  **variable d'environnement**, jamais en dur).
- **L'intercepteur** est la pièce maîtresse : **avant chaque requête**, il
  ajoute automatiquement l'en-tête `Authorization: Bearer <token>`. Grâce à lui,
  on n'a **jamais** à penser au jeton ailleurs dans le code : toutes les requêtes
  vers les routes protégées sont authentifiées **automatiquement**.

### 6.5 `components/ProtectedRoute.jsx` — le videur

```jsx
export default function ProtectedRoute({ children }) {
  const { token } = useAuth()
  if (!token) {
    return <Navigate to="/login" replace />
  }
  return children
}
```

Minuscule mais essentiel : s'il n'y a **pas de jeton**, on **redirige** vers
`/login`. Sinon, on affiche la page demandée (`children`). C'est le pendant
**frontend** de `get_current_user` côté backend.

### 6.6 `components/NavBar.jsx` — la barre de navigation

Affiche des liens **différents selon l'état de connexion** :

```jsx
const { token, user, logout } = useAuth()
...
{token ? (
  <>
    <span className="ce-userchip"><span className="ce-avatar">{initiale}</span>{user?.nom}</span>
    <button onClick={handleLogout}>Déconnexion</button>
  </>
) : (
  <>
    <NavLink to="/login">Connexion</NavLink>
    <Link to="/register">Inscription</Link>
  </>
)}
```

- C'est du **rendu conditionnel** : `condition ? siVrai : siFaux`. Connecté → on
  voit son nom + « Déconnexion ». Sinon → « Connexion » + « Inscription ».
- Les liens « Repas / Carte / Proposer » ne s'affichent que si `token` existe.

### 6.7 `pages/Login.jsx` et `pages/Register.jsx` — les formulaires

Même structure (un **formulaire contrôlé**) :

```jsx
const [email, setEmail] = useState('')
const [password, setPassword] = useState('')
const [error, setError] = useState(null)

const handleSubmit = async (e) => {
  e.preventDefault()                 // empêche le rechargement par défaut du navigateur
  setError(null)
  try {
    await login(email, password)
    navigate('/meals')               // succès → on va à la liste
  } catch (err) {
    setError(err.response?.data?.detail || 'Échec de la connexion')
  }
}
...
<input value={email} onChange={(e) => setEmail(e.target.value)} required />
```

- **Formulaire contrôlé** : la valeur de chaque champ est dans un `useState`.
  `value={email}` affiche l'état ; `onChange={... setEmail(...)}` met l'état à
  jour à chaque frappe. React reste la **source de vérité**.
- `e.preventDefault()` empêche le comportement HTML par défaut (qui rechargerait
  la page).
- En cas d'erreur de l'API, on affiche le message renvoyé par le backend
  (`err.response.data.detail`). Le `?.` (« optional chaining ») évite de planter
  si une partie est absente.
- `Register` enchaîne **inscription puis connexion automatique**, puis redirige.

### 6.8 `pages/MealList.jsx` — la liste des repas

```jsx
const [meals, setMeals] = useState([])
const [filtre, setFiltre] = useState('tous')

useEffect(() => {
  api.get('/meals')
    .then((res) => setMeals(res.data))
    .catch(() => setError('Impossible de charger les repas.'))
    .finally(() => setLoading(false))
}, [])
```

- `useEffect(..., [])` avec un tableau **vide** : le code s'exécute **une seule
  fois**, au chargement de la page. On va chercher les repas, on les met dans
  l'état `meals`, ce qui **déclenche l'affichage**.

```jsx
const FILTRES = [
  { key: 'tous',    label: 'Tous',        match: () => true },
  { key: 'mes',     label: 'Mes repas',   match: (m) => m.est_cuisinier },
  { key: 'inscrit', label: 'Inscrit',     match: (m) => m.est_inscrit },
  { key: 'dispo',   label: 'Disponibles', match: (m) => !m.est_cuisinier && !m.est_inscrit && !m.complet },
]
const visibles = meals.filter(FILTRES.find((f) => f.key === filtre).match)
```

- Les **filtres** (Tous / Mes repas / Inscrit / Disponibles) utilisent les champs
  `est_cuisinier`, `est_inscrit`, `complet` que **le backend a calculés**. On
  `filter`-e simplement la liste selon le filtre choisi.

```jsx
{visibles.map((m) => (
  <div key={m.id}>
    <Link to={`/meals/${m.id}`}>
      <div className="card ce-meal-card">
        ...
        <h5>{m.titre}</h5>
        <span>👥 {m.nombre_inscrits}/{m.nombre_max_convives} inscrits</span>
      </div>
    </Link>
  </div>
))}
```

- `.map(...)` **transforme** chaque repas en une **carte** cliquable. C'est la
  façon standard d'afficher une **liste** en React.
- `key={m.id}` aide React à **suivre** chaque élément (obligatoire dans une
  liste).
- Chaque carte est un `<Link>` vers `/meals/<id>` (la page détail).

### 6.9 `pages/MealDetail.jsx` — le détail d'un repas

C'est la page la plus complète. Elle :

```jsx
const { id } = useParams()                 // récupère le :id de l'URL
const { user } = useAuth()

const load = useCallback(() => {
  api.get(`/meals/${id}`).then((res) => setMeal(res.data)).catch(...)
}, [id])
useEffect(() => { load() }, [load])
```

- `useParams()` lit l'**id** dans l'URL ; on **charge** le repas correspondant.
- `useCallback` mémorise la fonction `load` pour pouvoir la **rappeler** après une
  action (s'inscrire, se désinscrire) afin de **rafraîchir** l'affichage.

```jsx
const isCook = user && meal.cuisinier_id === user.id
const isRegistered = user && meal.convives.some((c) => c.id === user.id)
const isPast = new Date(meal.date_heure) < new Date()
```

- On calcule la **situation** de l'utilisateur : est-il le cuisinier ? inscrit ?
  le repas est-il passé ? Ces booléens pilotent l'affichage.

```jsx
{isCook ? (
  <button onClick={handleDelete}>Supprimer le repas</button>
) : isRegistered ? (
  <button onClick={handleUnregister}>Se désinscrire</button>
) : (
  <button onClick={handleRegister} disabled={meal.complet}>
    {meal.complet ? 'Repas complet' : "S'inscrire à ce repas"}
  </button>
)}

{isPast && (isCook || isRegistered) && <RatingSection meal={meal} />}
{(isCook || isRegistered) && <Chat mealId={meal.id} />}
```

- Le **bon bouton** s'affiche selon la situation (supprimer / se désinscrire /
  s'inscrire).
- La **section de notation** n'apparaît que si le repas est **passé** **et** qu'on
  est participant.
- Le **chat** n'apparaît que pour les **participants**.
- On voit aussi la **répartition des coûts** (`meal.repartition`) et la liste des
  convives, chacun avec un `<ReputationBadge>`.

### 6.10 `pages/MealCreate.jsx` — créer un repas

Un grand **formulaire contrôlé**, regroupé dans un seul objet d'état :

```jsx
const [form, setForm] = useState({ titre: '', description: '', date_heure: '',
  latitude: null, longitude: null, prix_par_personne: '', nombre_max_convives: '',
  allergenes: '', regimes_compatibles: '' })

const update = (champ) => (e) => setForm({ ...form, [champ]: e.target.value })
```

- `update('titre')` renvoie une fonction de gestion du champ « titre ». Le
  `{ ...form, [champ]: ... }` **copie** l'objet en ne changeant que le champ
  concerné (on ne **modifie jamais** l'état directement en React).

```jsx
const toList = (texte) => {
  const items = texte.split(',').map((s) => s.trim()).filter(Boolean)
  return items.length ? items : null
}
```

- Transforme `"gluten, lactose"` en `["gluten", "lactose"]` (les `ARRAY` côté
  backend).

```jsx
if (form.latitude == null || form.longitude == null) {
  setError('Veuillez définir le lieu du repas ...'); return
}
const payload = { ..., prix_par_personne: parseFloat(form.prix_par_personne),
  nombre_max_convives: parseInt(form.nombre_max_convives, 10), ... }
const res = await api.post('/meals', payload)
navigate(`/meals/${res.data.id}`)
```

- On **valide** que le lieu est défini, on **convertit** les nombres (les champs
  HTML renvoient du texte), on **envoie** au backend, puis on **redirige** vers
  le repas créé.
- Le **lieu** est choisi via le composant `<LocationPicker>` (carte + recherche
  d'adresse).

### 6.11 `pages/MapPage.jsx` — la carte des repas

```jsx
useEffect(() => { api.get('/meals').then((res) => setMeals(res.data)).catch(() => {}) }, [])

useEffect(() => {
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      (pos) => { setCenter([pos.coords.latitude, pos.coords.longitude]); setReady(true) },
      () => setReady(true),
      { timeout: 5000 },
    )
  } else setReady(true)
}, [])
```

- On charge les repas **et** on demande la **position de l'utilisateur** (API du
  navigateur). En cas de refus ou d'erreur, on garde le centre par défaut
  (Paris).

```jsx
<MapContainer center={center} zoom={13} style={{ height: '70vh' }}>
  <TileLayer attribution='© OpenStreetMap' url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
  {meals.map((m) => (
    <Marker key={m.id} position={[m.latitude, m.longitude]}>
      <Popup>
        <strong>{m.titre}</strong><br/>{m.prix_par_personne} € / personne<br/>
        <Link to={`/meals/${m.id}`}>Voir le détail →</Link>
      </Popup>
    </Marker>
  ))}
</MapContainer>
```

- `<MapContainer>` = la carte. `<TileLayer>` = le **fond** de carte
  (OpenStreetMap). Chaque repas devient un `<Marker>` (épingle) avec une `<Popup>`
  au clic.

### 6.12 `components/LocationPicker.jsx` — choisir un lieu

Permet de définir le lieu d'un repas de **deux façons** : taper une **adresse**
(géocodage) ou **cliquer** sur la carte.

```jsx
function ClickHandler({ onPick }) {
  useMapEvents({ click(e) { onPick(e.latlng.lat, e.latlng.lng) } })
  return null
}
```

- Un petit composant qui **écoute les clics** sur la carte et remonte les
  coordonnées.

```jsx
const search = async () => {
  const url = `https://nominatim.openstreetmap.org/search?format=json&limit=1&q=${encodeURIComponent(address)}`
  const res = await fetch(url, { headers: { 'Accept-Language': 'fr' } })
  const data = await res.json()
  if (!data.length) { setError('Adresse introuvable.'); return }
  onChange(parseFloat(data[0].lat), parseFloat(data[0].lon))
}
```

- **Géocodage** : on demande à **Nominatim** (service gratuit d'OpenStreetMap) de
  transformer une **adresse en coordonnées**. Au clic sur la carte, on fait
  l'inverse (« géocodage inverse ») pour **retrouver l'adresse**.
- `onChange(lat, lon)` **remonte** le résultat au formulaire parent
  (`MealCreate`).

### 6.13 `components/Chat.jsx` — le chat en temps réel

```jsx
const WS_BASE = API_URL.replace(/^http/, 'ws')   // http→ws, https→wss

useEffect(() => {
  api.get(`/meals/${mealId}/messages`).then((res) => setMessages(res.data)).catch(() => {})

  const ws = new WebSocket(`${WS_BASE}/ws/meals/${mealId}/chat?token=${token}`)
  wsRef.current = ws
  ws.onopen = () => setConnected(true)
  ws.onclose = () => setConnected(false)
  ws.onmessage = (event) => {
    const msg = JSON.parse(event.data)
    setMessages((prev) => (prev.some((m) => m.id === msg.id) ? prev : [...prev, msg]))
  }
  return () => ws.close()
}, [mealId, token])
```

- À l'ouverture : on **charge l'historique** (REST) **et** on ouvre la connexion
  **WebSocket** (avec le jeton dans l'URL, comme le backend l'attend).
- `ws.onmessage` : à chaque message **poussé** par le serveur, on l'**ajoute** à
  la liste (avec un anti-doublon par `id`).
- `return () => ws.close()` : quand on **quitte** la page, React appelle cette
  fonction de **nettoyage** qui ferme proprement la connexion.

```jsx
const send = (e) => {
  e.preventDefault()
  const contenu = text.trim()
  if (!contenu || wsRef.current?.readyState !== WebSocket.OPEN) return
  wsRef.current.send(JSON.stringify({ contenu }))
  setText('')
}
```

- À l'envoi, on transmet le message **par le WebSocket** (pas par HTTP). On ne
  l'affiche **pas** localement : il **reviendra** via la diffusion du serveur (ce
  qui garantit que tout le monde voit exactement la même chose).
- L'affichage **aligne à droite** ses propres messages (en bleu) et à gauche ceux
  des autres — un classique des messageries.

### 6.14 `components/RatingSection.jsx` et `ReputationBadge.jsx`

- **`RatingSection`** affiche un **petit formulaire de notation** pour chaque
  personne que l'utilisateur peut noter (le cuisinier note les convives ; un
  convive note le cuisinier). Les personnes **déjà notées** sont marquées « ✓
  déjà noté » (on évite les doublons côté interface, en plus du backend).
- **`ReputationBadge`** est un mini-composant **réutilisable** : on lui donne un
  `userId`, il appelle `/users/{id}/reputation` et affiche « ★ 4.5 (3 avis) » ou
  « Pas encore d'avis ». On le réutilise sur la page détail et la liste des
  convives.

### 6.15 `leafletIcons.js` — un petit correctif technique

Par défaut, Leaflet cherche ses images d'épingles à des chemins qui n'existent
plus après la construction du projet par Vite. Ce fichier **importe
explicitement** les images et les déclare comme icônes par défaut, pour que les
marqueurs s'affichent correctement. Un détail, mais sans lui les épingles
seraient invisibles.

### 6.16 `vite.config.js` — la configuration du frontend

```jsx
export default defineConfig({
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      manifest: { name: 'CuisineEnsemble', short_name: 'Cuisine', display: 'standalone', icons: [...] },
      devOptions: { enabled: true },
    }),
  ],
  server: { host: true, port: 5173, watch: { usePolling: true } },
})
```

- `react()` active le support de React/JSX.
- `VitePWA(...)` transforme l'app en **PWA** : génère le **manifeste** (nom,
  icônes, couleurs) et le **service worker**, ce qui la rend **installable** sur
  mobile.
- `server: { port: 5173 }` : le port du serveur de développement.

---

## 7. Docker : tout faire tourner sans rien installer

### 7.1 Les `Dockerfile`

Un **Dockerfile** est une **recette** pour construire l'image d'un conteneur.

**Backend** (`backend/Dockerfile`) :

```dockerfile
FROM python:3.12-slim          # On part d'une image contenant Python 3.12
WORKDIR /app                   # Dossier de travail dans le conteneur
COPY requirements.txt .        # On copie d'abord la liste des dépendances...
RUN pip install --no-cache-dir -r requirements.txt   # ...et on les installe
COPY . .                       # Puis on copie le reste du code
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

- On copie `requirements.txt` **avant** le code : tant que les dépendances ne
  changent pas, Docker **réutilise le cache** et n'a pas à tout réinstaller à
  chaque modif de code (gain de temps).
- `CMD [...]` est la **commande lancée** au démarrage : Uvicorn sert l'API.

**Frontend** (`frontend/Dockerfile`) : même logique, avec `node:20-alpine`,
`npm install`, et `npm run dev` pour lancer Vite.

### 7.2 `docker-compose.yml` — l'orchestration

C'est le **chef d'orchestre** : il décrit les **3 services** et les lance
ensemble avec `docker compose up`.

```yaml
services:
  db:                                   # 1) La base PostgreSQL
    image: postgres:16-alpine
    environment: { POSTGRES_USER: ${POSTGRES_USER}, ... }
    volumes: [ postgres_data:/var/lib/postgresql/data ]   # données persistantes
    healthcheck: { test: ["CMD-SHELL", "pg_isready ..."] }

  backend:                              # 2) L'API FastAPI
    build: ./backend
    depends_on: { db: { condition: service_healthy } }    # attend que la base soit prête
    environment: { POSTGRES_HOST: db, JWT_SECRET_KEY: ${JWT_SECRET_KEY}, ... }
    ports: ["8000:8000"]
    volumes: [ ./backend:/app ]         # le code local est monté → rechargement à chaud
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

  frontend:                             # 3) Le frontend React
    build: ./frontend
    depends_on: [ backend ]
    ports: ["5173:5173"]
    volumes: [ ./frontend:/app, /app/node_modules ]

volumes:
  postgres_data:                        # stockage durable de la base
```

Points clés pour un débutant :

- **`environment`** : les variables (mots de passe, clé JWT…) viennent du fichier
  `.env`. `${POSTGRES_USER}` est **remplacé** par sa valeur. Aucun secret en dur.
- **`ports: ["8000:8000"]`** : relie le **port de la machine** au **port du
  conteneur**. C'est ce qui rend l'API joignable sur `localhost:8000`.
- **`volumes`** :
  - `postgres_data` rend les **données persistantes** (la base **survit** à
    l'arrêt des conteneurs) ;
  - `./backend:/app` **monte votre code** dans le conteneur → toute modif est
    prise en compte **sans reconstruire** (avec `--reload`).
- **`depends_on` + `healthcheck`** : le backend **attend** que la base soit
  réellement **prête** avant de démarrer (sinon il planterait au lancement).
- **`POSTGRES_HOST: db`** : à l'intérieur du réseau Docker, les services
  s'appellent **par leur nom**. Le backend joint la base via le nom `db`, pas via
  `localhost`.

> En résumé, **une seule commande** (`docker compose up`) démarre la base, le
> backend et le frontend, configurés et reliés entre eux. C'est tout l'intérêt de
> Docker.

---

## 8. Scénarios complets : « que se passe-t-il quand… »

Pour relier toutes les briques, suivons quelques actions **de bout en bout**.

### 8.1 « Je me connecte »

1. Sur `/login`, je tape mon email et mon mot de passe (page `Login.jsx`,
   formulaire contrôlé).
2. `handleSubmit` appelle `login(email, password)` du `AuthContext`.
3. `AuthContext` envoie `POST /auth/login` via Axios.
4. **Backend** (`auth.py`) : cherche l'utilisateur, **vérifie le mot de passe**
   avec bcrypt, crée un **jeton JWT** et le renvoie.
5. **Frontend** : stocke le jeton dans `localStorage`, met à jour l'état, appelle
   `/auth/me` pour récupérer le profil.
6. `navigate('/meals')` : redirection vers la liste. La `NavBar` affiche
   désormais mon nom.

### 8.2 « J'affiche la liste des repas »

1. `/meals` est une route **protégée** : `ProtectedRoute` vérifie le jeton.
2. `MealList.jsx` fait `GET /meals` (l'**intercepteur** Axios ajoute le jeton
   automatiquement).
3. **Backend** (`meals.py`) : `get_current_user` valide le jeton, puis on liste
   les repas en les **enrichissant** (`est_cuisinier`, `est_inscrit`, `complet`).
4. **Frontend** : affiche une **carte** par repas avec `.map(...)`, et les
   filtres fonctionnent grâce aux champs enrichis.

### 8.3 « Je m'inscris à un repas »

1. Page détail (`MealDetail.jsx`), clic sur « S'inscrire ».
2. `POST /meals/3/register`.
3. **Backend** : vérifie que le repas existe, que je ne suis pas le cuisinier,
   que je ne suis pas déjà inscrit, que le repas n'est pas complet — sinon erreur
   explicite. Sinon, crée l'inscription.
4. **Frontend** : `load()` recharge le repas → le bouton devient « Se
   désinscrire », la **répartition des coûts** se met à jour (un inscrit de
   plus).

### 8.4 « J'écris dans le chat »

1. Le composant `Chat.jsx` a déjà **ouvert un WebSocket** (avec mon jeton dans
   l'URL) et chargé l'historique.
2. Je tape un message et clique « Envoyer » → le texte part **par le WebSocket**.
3. **Backend** (`chat.py`) : reçoit le message, le **sauvegarde** en base, puis
   le **diffuse** à **tous** les participants connectés à ce repas.
4. **Tous les navigateurs** connectés (dont le mien) reçoivent le message via
   `ws.onmessage` et l'affichent **instantanément**.

### 8.5 « Je note quelqu'un après le repas »

1. Le repas est **passé** et je suis participant → `RatingSection` s'affiche.
2. Je choisis une note (1–5) et un commentaire → `POST /meals/3/ratings`.
3. **Backend** (`ratings.py`) : passe les **6 vérifications** (repas passé,
   participant, pas soi-même, sens cuisinier⇄convive, pas de doublon…) puis
   enregistre.
4. La **réputation** de la personne notée (calculée par `users.py` avec
   `AVG`/`COUNT`) est mise à jour, visible sur son profil et via le
   `ReputationBadge`.

---

## 9. Glossaire

| Terme | Définition simple |
|---|---|
| **Frontend** | La partie visible, dans le navigateur (ici React). |
| **Backend** | Le programme serveur qui gère données et règles (ici FastAPI). |
| **Base de données** | Là où les données sont stockées durablement (PostgreSQL). |
| **API** | L'ensemble des URL/actions que le serveur sait traiter. |
| **HTTP** | Le langage de communication client ↔ serveur (requête/réponse). |
| **Requête / Réponse** | La question du client / la réponse du serveur. |
| **JSON** | Format texte d'échange des données (clés/valeurs). |
| **GET/POST/PUT/DELETE** | Lire / créer / modifier / supprimer. |
| **Route** | Une URL associée à une fonction du backend. |
| **Routeur** | Un regroupement de routes par thème. |
| **Modèle (ORM)** | Une classe Python qui correspond à une table. |
| **ORM** | Outil qui traduit objets Python ↔ SQL (ici SQLAlchemy). |
| **Schéma (Pydantic)** | La forme attendue des données + leur validation. |
| **Migration** | Un changement versionné de la structure de la base (Alembic). |
| **JWT** | Jeton signé prouvant l'identité à chaque requête. |
| **Hachage / bcrypt** | Transformer un mot de passe en empreinte irréversible. |
| **CORS** | Règle de sécurité autorisant le frontend à appeler l'API. |
| **Middleware** | Code exécuté autour de chaque requête. |
| **Dépendance (Depends)** | Service injecté automatiquement dans une route (DB, user…). |
| **Composant (React)** | Brique réutilisable d'interface (une fonction → du JSX). |
| **JSX** | Du HTML écrit à l'intérieur du JavaScript. |
| **State (useState)** | Données réactives d'un composant ; les changer ré-affiche l'écran. |
| **useEffect** | Exécute du code à un moment précis (ex. au chargement). |
| **Context (React)** | Mémoire partagée entre composants (ici l'authentification). |
| **Hook** | Fonction React réutilisable (`useState`, `useEffect`, `useAuth`…). |
| **localStorage** | Stockage du navigateur qui survit au rechargement. |
| **WebSocket** | Canal permanent bidirectionnel pour le temps réel (chat). |
| **PWA** | Application web installable comme une app mobile. |
| **Docker / conteneur** | Emballe une app et son environnement pour qu'elle tourne partout. |
| **Docker Compose** | Lance plusieurs conteneurs ensemble. |
| **Variable d'environnement** | Réglage/secret fourni hors du code (`.env`). |

---

### Pour aller plus loin

- La **documentation interactive** de l'API est générée automatiquement par
  FastAPI : lancez le projet et ouvrez <http://localhost:8000/docs>. Vous pouvez
  y **tester chaque route** depuis le navigateur.
- Le `README.md` du projet explique **l'installation** pas à pas (Windows,
  Docker ou natif).
- `docs/DOCUMENTATION_TECHNIQUE.md` donne une vue plus **technique** des choix
  d'architecture.

> **Conseil d'apprentissage :** ne cherchez pas à tout mémoriser. Gardez en tête
> le **va-et-vient** « le frontend demande → le backend vérifie et répond → la
> base stocke ». Relisez ensuite chaque fichier en vous demandant *où* il se
> situe dans ce va-et-vient. Tout finit par s'emboîter. 🍲
