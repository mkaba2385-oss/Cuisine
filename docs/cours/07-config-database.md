## Module 7 — Les fondations du backend : configuration et connexion

Maintenant que tu sais décrire des tables avec des modèles (Module 6), il faut **brancher** ton application Python sur la vraie base de données PostgreSQL, et le faire **proprement**. Ce module pose deux fondations : la **configuration** (où sont rangés les réglages et les secrets) et la **connexion** (comment dialoguer avec la base). Ce sont les fondations sur lesquelles tout le reste de "CuisineEnsemble" s'appuie.

### Aucun secret en dur dans le code

Une application a besoin d'informations sensibles : le mot de passe de la base de données, une clé secrète pour signer les jetons de connexion, etc. La règle d'or est simple :

> ⚠️ **Piège courant**
> On n'écrit **jamais** un secret directement dans le code (on dit "en dur"). Le code part souvent sur GitHub, est lu par plusieurs personnes, et change selon l'environnement (ton ordinateur, le serveur de production…). Un mot de passe écrit dans le code, c'est comme coller le code de ta carte bancaire sur ta carte.

La solution : on range les secrets et les réglages **à l'extérieur** du code, dans des **variables d'environnement**, regroupées dans un fichier nommé `.env`.

> 💡 **Concept**
> Une **variable d'environnement** est une valeur fournie à l'application par son environnement (le système, ou un fichier `.env`), et non écrite dans le code. Le fichier `.env` ressemble à ceci :
> ```
> POSTGRES_USER=cuisine
> POSTGRES_PASSWORD=motdepassesecret
> JWT_SECRET_KEY=uneclesecrete
> ```
> Ce fichier n'est **pas** envoyé sur GitHub (on l'ajoute au `.gitignore`). Chaque environnement a son propre `.env`.

**Analogie.** Le code est la recette de cuisine que l'on peut partager publiquement. Le `.env`, c'est ton trousseau de clés personnel : la recette dit "ouvre le placard", mais la clé du placard reste chez toi.

### `pydantic-settings` : lire la configuration proprement

Lire un fichier `.env` à la main serait pénible et risqué (oublis, fautes de frappe, mauvais types). On utilise la bibliothèque **`pydantic-settings`**, qui lit automatiquement les variables d'environnement, **vérifie leur type**, applique des valeurs par défaut et signale ce qui manque.

> 💡 **Concept**
> `pydantic-settings` transforme un fichier `.env` en un objet Python sûr : chaque réglage devient un attribut, avec son type garanti. Si une variable obligatoire manque, l'application refuse de démarrer avec un message clair, plutôt que de planter plus tard de façon mystérieuse.

### Le fichier `config.py` ligne par ligne

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
```

- `class Settings(BaseSettings):` crée une classe `Settings` qui hérite de `BaseSettings` (fournie par `pydantic-settings`). Cet héritage lui donne le pouvoir de lire automatiquement les variables d'environnement.
- `model_config = SettingsConfigDict(...)` configure ce comportement :
  - `env_file=".env"` : "lis le fichier `.env`".
  - `extra="ignore"` : "si le `.env` contient des variables que je ne connais pas, ignore-les" (au lieu de provoquer une erreur).

```python
    postgres_user: str
    postgres_password: str
    postgres_db: str
```

- Trois réglages **sans valeur par défaut**. `: str` indique qu'on attend un **texte**. Comme il n'y a pas de `= ...`, ils sont **obligatoires** : l'application ne démarrera pas s'ils manquent dans le `.env`.
- Astuce de correspondance : l'attribut `postgres_user` lit automatiquement la variable `POSTGRES_USER` (majuscules). `pydantic-settings` fait la conversion tout seul.

```python
    postgres_host: str = "db"
    postgres_port: int = 5432
```

- Ici, il y a une **valeur par défaut** (`= "db"` et `= 5432`). Si la variable n'est pas dans le `.env`, c'est cette valeur qui est utilisée.
- `postgres_port: int` attend un **entier**. `pydantic-settings` convertit et vérifie le type automatiquement.

> 💡 **Concept**
> **Pourquoi des valeurs par défaut ?** Pour les réglages qui sont presque toujours les mêmes. Avec Docker, la base est souvent accessible à l'adresse `db` sur le port `5432`. Mettre une valeur par défaut évite de devoir tout réécrire dans chaque `.env`, tout en gardant la possibilité de la changer si besoin. À l'inverse, un mot de passe n'a **pas** de défaut : il doit être fourni explicitement.

```python
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
```

- `jwt_secret_key: str` : la clé secrète pour signer les jetons d'authentification. Obligatoire, et évidemment jamais en dur.
- `jwt_algorithm: str = "HS256"` : l'algorithme de signature, avec une valeur par défaut standard.
- `access_token_expire_minutes: int = 60` : durée de validité d'un jeton, 60 minutes par défaut.

```python
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
```

- `cors_origins` liste les adresses du site web autorisées à contacter ce backend (le CORS sera vu plus tard). C'est un **seul texte** contenant plusieurs adresses séparées par des virgules.

```python
    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]
```

- `@property` est un **décorateur** : il transforme une méthode en attribut "calculé". On l'utilisera sans parenthèses : `settings.cors_origins_list`, comme si c'était une simple variable, mais sa valeur est calculée à la volée.
- `self.cors_origins.split(",")` découpe le texte en une liste, en coupant à chaque virgule.
- `o.strip()` enlève les espaces autour de chaque adresse.
- `if o.strip()` ignore les morceaux vides (par exemple une virgule en trop).
- Résultat : une vraie **liste** Python d'adresses propres, à partir du texte unique.

> 💡 **Concept**
> Un `@property` sert à **dériver** une valeur à partir d'autres. Ici, on stocke les adresses sous forme de texte (pratique dans un `.env`), mais le reste du code a besoin d'une liste. Le `@property` fait la conversion automatiquement, sans dupliquer l'information.

```python
    @property
    def database_url(self) -> str:
        return (f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
                f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}")
```

- Encore un `@property`. Il construit l'**URL de connexion** complète à la base, à partir des réglages individuels.
- Les `f"..."` sont des **f-strings** : tout ce qui est entre `{...}` est remplacé par la valeur de l'attribut.
- Décortiquons l'URL produite, par exemple `postgresql+psycopg2://cuisine:motdepasse@db:5432/cuisinedb` :
  - `postgresql+psycopg2` : le type de base (`postgresql`) et le pilote Python utilisé pour lui parler (`psycopg2`).
  - `cuisine:motdepasse` : l'utilisateur et son mot de passe.
  - `@db:5432` : l'adresse du serveur (`db`) et son port (`5432`).
  - `/cuisinedb` : le nom de la base de données à utiliser.

> ✅ **À retenir**
> L'URL de connexion est **assemblée** à partir des réglages plutôt qu'écrite à la main. Si tu changes de mot de passe dans le `.env`, l'URL se met à jour toute seule. Une seule source de vérité, zéro répétition.

```python
settings = Settings()
```

- Cette ligne **crée l'objet** `Settings`. À ce moment précis, `pydantic-settings` lit le `.env`, vérifie les types, applique les défauts et signale les manques.
- `settings` est une **instance unique** que l'on importe partout dans le projet (`from app.config import settings`). Ainsi, tout le code lit la même configuration, chargée une seule fois.

> 💡 **Concept**
> Créer l'objet une seule fois, puis l'importer partout, s'appelle un **singleton**. Avantage : la configuration est lue une fois pour toutes au démarrage, et reste cohérente dans toute l'application.

### Le fichier `database.py` ligne par ligne

Ce fichier crée la connexion réelle à la base et les outils pour l'utiliser.

```python
engine = create_engine(settings.database_url, pool_pre_ping=True)
```

- `create_engine(...)` crée l'**engine** (le "moteur") : l'objet central qui sait se connecter à PostgreSQL. Il utilise l'URL calculée par notre `@property` (`settings.database_url`).
- `pool_pre_ping=True` : l'engine garde un **pool** (une réserve) de connexions prêtes à l'emploi. Avant de réutiliser une connexion, il envoie un petit "ping" pour vérifier qu'elle est toujours vivante. Si elle est morte (le serveur a coupé une connexion inactive), il en ouvre une neuve.

> 💡 **Concept**
> L'**engine** est comme le standard téléphonique de l'entreprise : il gère un ensemble de lignes téléphoniques (le pool de connexions) vers la base. `pool_pre_ping=True`, c'est vérifier la tonalité avant de parler, pour éviter de tomber sur une ligne coupée.

```python
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

- `sessionmaker(...)` crée une **fabrique de sessions** : un objet dont le seul rôle est de produire des sessions à la demande. On l'appelle `SessionLocal`.
- `bind=engine` rattache cette fabrique à notre engine : les sessions qu'elle produit utiliseront ce moteur de connexion.
- `autocommit=False` : les modifications ne sont **pas** enregistrées automatiquement. On décide nous-mêmes du bon moment avec `db.commit()`. C'est plus sûr.
- `autoflush=False` : SQLAlchemy n'envoie pas les changements en attente à la base à n'importe quel moment ; on garde le contrôle.

> 💡 **Concept**
> Une **session** est une **conversation** avec la base de données. Tu y poses tes questions (lectures) et tu y déposes tes changements (créations, modifications). Tant que tu n'as pas fait `commit()`, rien n'est définitivement enregistré : tu peux tout annuler. Une session sert le temps d'une opération, puis se ferme.

```python
Base = declarative_base()
```

- `declarative_base()` crée la classe **`Base`** : la fameuse classe parente dont héritent **tous** les modèles du Module 6 (`class User(Base)`, `class Meal(Base)`…). C'est elle qui relie les modèles à l'engine et permet de générer les tables.

> ✅ **À retenir**
> Voici la chaîne complète : `settings` fournit l'URL → `engine` se connecte avec cette URL → `SessionLocal` fabrique des sessions branchées sur l'engine → `Base` est le parent des modèles qui décrivent les tables. Tout part de la configuration.

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

Cette petite fonction est l'un des éléments les plus importants du backend. Décortiquons-la.

- `db = SessionLocal()` : on **ouvre** une nouvelle session (une nouvelle conversation avec la base).
- `try: ... finally: ...` : un bloc de sécurité. Le code du `try` s'exécute, et **quoi qu'il arrive** (succès **ou** erreur), le bloc `finally` s'exécutera toujours.
- `yield db` : `yield` "prête" la session au code qui en a besoin, puis **met la fonction en pause** ici. Le code appelant utilise la session, et quand il a fini, la fonction reprend juste après le `yield`.
- `db.close()` (dans le `finally`) : on **ferme** la session, libérant la connexion pour la rendre au pool. Grâce au `finally`, la session est fermée même si une erreur survient pendant son utilisation.

> 💡 **Concept**
> `get_db` suit un **pattern d'ouverture/fermeture garantie** : "ouvre la ressource, prête-la, puis ferme-la toujours". C'est exactement le rôle du couple `yield` / `finally`. On ne risque jamais de laisser une session ouverte et d'épuiser le pool de connexions.

> ⚠️ **Piège courant**
> Oublier de fermer une session est une erreur fréquente : les connexions s'accumulent, le pool se vide, et l'application finit par ne plus pouvoir parler à la base. Le `finally: db.close()` rend cet oubli impossible.

**Comment cette fonction est-elle utilisée ?** Avec FastAPI, on l'**injecte** dans les routes grâce à `Depends(get_db)`. Cela ressemble à ceci (aperçu) :

```python
def lire_repas(db = Depends(get_db)):
    ...
```

- `Depends(get_db)` dit à FastAPI : "avant d'exécuter cette route, appelle `get_db`, récupère la session qu'elle prête (`yield db`), et donne-la-moi dans la variable `db`". À la fin de la route, FastAPI reprend `get_db` après le `yield` et déclenche le `db.close()`.

> 💡 **Concept**
> Ce mécanisme s'appelle l'**injection de dépendances** : tu **déclares** ce dont tu as besoin (une session de base) et le framework te le **fournit** automatiquement, puis nettoie après usage. Tu n'ouvres ni ne fermes la session toi-même. Nous approfondirons ce concept dans un module dédié ; pour l'instant, retiens l'idée générale.

> 📝 **Exercice**
> Dans `get_db`, identifie : (1) la ligne qui ouvre la session, (2) la ligne qui la prête, (3) la ligne qui la ferme. Explique en une phrase pourquoi le `db.close()` est placé dans le `finally` et non juste après le `yield`.

### ✅ Ce qu'il faut retenir

- **Aucun secret en dur** : les mots de passe et clés vivent dans le fichier `.env` (jamais sur GitHub), sous forme de **variables d'environnement**.
- **`pydantic-settings`** lit le `.env`, vérifie les types, applique les valeurs par défaut et signale ce qui manque.
- Dans `Settings` : pas de défaut = réglage **obligatoire** ; un défaut = réglage **facultatif** avec valeur de secours.
- Un **`@property`** calcule une valeur dérivée (la liste CORS, l'URL de la base) sans la dupliquer.
- `settings = Settings()` crée une **instance unique** importée partout (singleton), chargée une fois au démarrage.
- L'**engine** gère la connexion et un pool ; `pool_pre_ping=True` vérifie qu'une connexion est vivante avant de la réutiliser.
- Une **session** est une conversation avec la base ; `SessionLocal` la fabrique ; `Base` est le parent des modèles.
- `get_db` ouvre la session, la prête avec `yield`, et la ferme **toujours** dans `finally` ; FastAPI l'utilise via `Depends(get_db)` (injection de dépendances).

### 📝 Exercices de révision

1. Pourquoi ne met-on jamais un mot de passe directement dans le code ? Où le range-t-on à la place ?
2. Dans `Settings`, quelle est la différence entre `postgres_password: str` et `postgres_host: str = "db"` ? Lequel est obligatoire ?
3. Explique le rôle du `@property` `database_url`. Que se passe-t-il pour l'URL si l'on change `postgres_password` dans le `.env` ?
4. À quoi sert `pool_pre_ping=True` dans `create_engine` ? Donne l'analogie du téléphone.
5. Qu'est-ce qu'une "session" en SQLAlchemy, et que se passe-t-il tant qu'on n'a pas appelé `commit()` ?
6. Dans `get_db`, pourquoi place-t-on `db.close()` dans le bloc `finally` ? Que risquerait-on en l'oubliant ?
7. Avec tes propres mots, qu'est-ce que l'injection de dépendances `Depends(get_db)` apporte à une route FastAPI ?
