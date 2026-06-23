## Module 4 — L'architecture du projet (vue d'ensemble)

Avant d'écrire la moindre ligne de code, il faut comprendre la **forme générale** de notre application CuisineEnsemble. C'est exactement comme quand on visite une maison : avant de poser le papier peint, on veut savoir où sont la cuisine, les chambres et la plomberie. Ce module est ce plan de la maison.

### Une application « full-stack », c'est quoi ?

Une application moderne n'est pas un seul gros programme. C'est plutôt une **équipe** de plusieurs programmes qui se parlent. On dit qu'une application est **full-stack** (« toute la pile ») quand on s'occupe à la fois de ce que voit l'utilisateur ET de ce qui se passe dans les coulisses.

> 💡 **Concept**
> *Full-stack* veut dire que le projet couvre **toute la chaîne** : l'écran de l'utilisateur, le cerveau qui traite les demandes, et la mémoire qui stocke les données.

**Analogie : le restaurant.** Imagine un restaurant.
- La **salle** avec les menus et les serveurs : c'est ce que voit le client.
- La **cuisine** où l'on prépare les plats selon les commandes : c'est le cerveau.
- Le **garde-manger** (le frigo, les réserves) où sont stockés les ingrédients : c'est la mémoire.

Le client ne va jamais directement dans le garde-manger : il passe sa commande au serveur, qui la transmet à la cuisine, qui va chercher les ingrédients. Notre application fonctionne **exactement** comme ça.

### L'architecture « 3 tiers »

On appelle cette organisation en trois parties l'**architecture 3 tiers** (« tiers » se prononce comme « tiair », cela veut dire « niveaux »). Les trois niveaux sont :

1. Le **frontend** (la salle du restaurant) = l'interface visible.
2. Le **backend** (la cuisine) = la logique et les règles.
3. La **base de données** (le garde-manger) = le stockage.

> 💡 **Concept**
> *Frontend* = « façade avant », ce qui est devant les yeux de l'utilisateur. *Backend* = « arrière-boutique », ce qui travaille derrière, invisible.

Voici le grand schéma de notre projet, avec les **protocoles** (la langue que chaque partie utilise pour parler) et les **ports** (la « porte numérotée » par laquelle on entre) :

```
   NAVIGATEUR DE L'UTILISATEUR
   ┌───────────────────────────────┐
   │        FRONTEND (React)        │   <- La "salle"
   │        port 5173               │      Ce qu'on voit et clique
   └───────────────┬───────────────┘
                   │
                   │  HTTP + JSON   (demandes/réponses classiques)
                   │  WebSocket     (chat en temps réel)
                   │
   ┌───────────────▼───────────────┐
   │        BACKEND (FastAPI)       │   <- La "cuisine"
   │        port 8000               │      Décide, vérifie, calcule
   └───────────────┬───────────────┘
                   │
                   │  SQL   (langage des bases de données)
                   │
   ┌───────────────▼───────────────┐
   │   BASE DE DONNÉES (PostgreSQL) │   <- Le "garde-manger"
   │   port 5432                    │      Range et retrouve les données
   └───────────────────────────────┘
```

**Le rôle de chaque brique :**

- **Le frontend** affiche les pages, les boutons, les formulaires. Il ne « sait » rien par lui-même : dès qu'il a besoin d'une information (la liste des repas, par exemple), il la **demande** au backend. Il parle en **HTTP+JSON** (des messages texte bien rangés) et, pour le chat instantané, en **WebSocket** (un fil de discussion qui reste ouvert).

- **Le backend** est le **cerveau**. Il reçoit les demandes du frontend, vérifie qui a le droit de faire quoi (es-tu connecté ?), applique les règles (une note doit être entre 1 et 5), puis va chercher ou ranger les données dans la base. Il répond ensuite au frontend.

- **La base de données** ne fait que **stocker** et **retrouver** les informations de manière fiable et organisée. Elle parle **SQL**. Elle ne décide de rien : elle obéit au backend.

> ⚠️ **Piège courant**
> Le frontend ne parle **jamais directement** à la base de données. Tout passe par le backend. C'est une règle de sécurité fondamentale : sinon, n'importe qui pourrait fouiller dans le garde-manger.

### Pourquoi séparer frontend et backend ?

On pourrait se demander : pourquoi se compliquer la vie avec trois programmes au lieu d'un seul ? Parce que la séparation apporte d'énormes avantages.

- **Spécialisation.** Chaque partie fait une seule chose, bien. Le frontend se concentre sur le beau et le pratique ; le backend sur les règles et la sécurité.
- **Sécurité.** Les secrets (mots de passe, calculs sensibles) restent côté backend, jamais exposés à l'utilisateur.
- **Réutilisation.** Un même backend pourrait nourrir un site web *et* une application mobile, sans rien changer.
- **Travail en équipe.** Une personne peut améliorer la salle pendant qu'une autre réorganise la cuisine.

> 💡 **Concept**
> On appelle ça la **séparation des responsabilités** : chaque morceau a un rôle clair et ne marche pas sur les pieds des autres.

### Le tour du dépôt

Maintenant, ouvrons la maison et visitons chaque pièce. Voici l'arborescence réelle du projet, commentée :

```
cuisine/
├── docker-compose.yml     # Lance base + backend + frontend ensemble
├── .env                   # Secrets et réglages
├── backend/
│   ├── app/
│   │   ├── main.py        # Point d'entrée de l'API
│   │   ├── config.py      # Lecture des réglages (variables d'env)
│   │   ├── database.py    # Connexion PostgreSQL (engine, session, Base)
│   │   ├── security.py    # Mots de passe (bcrypt) + jetons JWT
│   │   ├── dependencies.py# get_current_user (protection des routes)
│   │   ├── participants.py# is_participant (qui participe à un repas)
│   │   ├── models/        # Les tables (User, Meal, Registration, Message, Rating)
│   │   ├── schemas/       # Formes des données échangées + validation (Pydantic)
│   │   └── routers/       # Routes: auth, meals, chat, ratings, users
│   ├── alembic/           # Migrations (historique de la structure de la base)
│   ├── tests/             # Tests automatisés (pytest)
│   └── seed.py            # Données de démonstration
└── frontend/
    └── src/
        ├── main.jsx       # Point d'entrée du frontend
        ├── App.jsx        # Pages et routes
        ├── api/client.js  # Outil d'appel à l'API (axios + jeton)
        ├── context/       # AuthContext (état de connexion partagé)
        ├── pages/         # Login, Register, MealList, MealDetail, MealCreate, MapPage, UserProfile
        └── components/    # NavBar, Chat, RatingSection, ReputationBadge, LocationPicker, ProtectedRoute
```

**À la racine.** Le fichier `docker-compose.yml` est le **chef d'orchestre** : il sait démarrer les trois briques d'un coup. Le fichier `.env` contient les **secrets et réglages** (mots de passe, clés), séparés du code pour ne jamais les divulguer.

**Dans `backend/app/`** se trouve le cerveau :
- `main.py` est le **point d'entrée** : c'est par lui que l'API démarre.
- `config.py` **lit les réglages** rangés dans `.env`.
- `database.py` établit la **connexion à PostgreSQL** (l'« engine », les sessions, la « Base »).
- `security.py` s'occupe des **mots de passe** (chiffrés avec bcrypt) et des **jetons JWT** (la carte d'accès du visiteur).
- `dependencies.py` contient `get_current_user`, qui **protège les routes** (vérifie qu'on est bien connecté).
- `participants.py` contient `is_participant`, qui dit **qui participe à un repas**.
- `models/` décrit **les tables** de la base (User, Meal, Registration, Message, Rating).
- `schemas/` définit **la forme des données** échangées et les **valide** (avec Pydantic).
- `routers/` regroupe **les routes** par thème : auth, meals, chat, ratings, users.

Toujours dans `backend/` : `alembic/` garde **l'historique de la structure** de la base (les migrations), `tests/` contient les **tests automatisés** (pytest), et `seed.py` remplit la base de **données de démonstration**.

**Dans `frontend/src/`** se trouve la salle :
- `main.jsx` est le **point d'entrée** du frontend.
- `App.jsx` gère **les pages et la navigation**.
- `api/client.js` est l'**outil qui appelle l'API** (avec axios, en joignant le jeton).
- `context/` contient `AuthContext`, l'**état de connexion partagé** par toutes les pages.
- `pages/` regroupe les **écrans complets** (Login, Register, MealList, etc.).
- `components/` regroupe les **morceaux réutilisables** (NavBar, Chat, ratings, carte…).

> ✅ **À retenir**
> `backend/` = le cerveau (Python). `frontend/` = ce qu'on voit (JavaScript/React). `docker-compose.yml` lance tout. `.env` cache les secrets.

### Le flux global d'une action utilisateur

Suivons une action concrète, de bout en bout. Imaginons qu'une utilisatrice clique sur « Voir les repas » :

```
1. Clic dans le FRONTEND (page MealList)
        │
        ▼
2. api/client.js envoie une demande HTTP au BACKEND (port 8000)
        │  (avec le jeton JWT pour prouver l'identité)
        ▼
3. Le BACKEND (router meals) vérifie le jeton via dependencies.py
        │
        ▼
4. Le BACKEND demande les repas à la BASE en SQL (port 5432)
        │
        ▼
5. La BASE renvoie les lignes ; le BACKEND les met en forme (schemas)
        │
        ▼
6. Le BACKEND répond en JSON au FRONTEND
        │
        ▼
7. Le FRONTEND affiche joliment la liste à l'écran
```

Chaque brique a fait sa part, et **uniquement** sa part. C'est cette discipline qui rend l'application solide et facile à faire évoluer.

> 📝 **Exercice**
> Sur une feuille, redessine le schéma des 3 tiers de mémoire, en plaçant les bons ports (5173, 8000, 5432) et les bons protocoles (HTTP+JSON, WebSocket, SQL).

### La « stack » technique

La **stack** (« la pile ») est la liste des outils choisis pour construire le projet. Voici la nôtre :

- **React + Vite** : pour le frontend (React construit l'interface, Vite la fait démarrer vite).
- **FastAPI** : pour le backend (un cadre Python rapide pour créer des API).
- **PostgreSQL + SQLAlchemy + Alembic** : pour les données (PostgreSQL stocke, SQLAlchemy permet d'y parler depuis Python, Alembic gère les changements de structure).
- **Leaflet** : pour afficher les cartes (localiser les repas).
- **Docker** : pour emballer et lancer le tout proprement, partout pareil.

> ⚠️ **Piège courant**
> On confond souvent « le langage » et « l'outil ». Python est le langage du backend ; FastAPI est l'outil construit par-dessus. De même, JavaScript est le langage du frontend ; React est l'outil.

### ✅ Ce qu'il faut retenir

- Une application **full-stack** couvre toute la chaîne : interface, logique, stockage.
- L'**architecture 3 tiers** = frontend (port 5173) + backend (port 8000) + base de données (port 5432).
- Les protocoles : **HTTP+JSON** et **WebSocket** entre frontend et backend, **SQL** entre backend et base.
- Le frontend **ne parle jamais directement** à la base : tout passe par le backend.
- On sépare les briques pour la **spécialisation**, la **sécurité**, la **réutilisation** et le **travail en équipe**.
- `backend/` est le cerveau en Python ; `frontend/` est la salle en React ; `docker-compose.yml` lance tout ; `.env` protège les secrets.
- La stack : **React+Vite, FastAPI, PostgreSQL+SQLAlchemy+Alembic, Leaflet, Docker**.

### 📝 Exercices de révision

1. Avec l'analogie du restaurant, dis quelle partie (salle, cuisine, garde-manger) correspond au frontend, au backend et à la base de données.
2. Cite les trois ports du projet et associe chacun à sa brique.
3. Explique en une phrase pourquoi le frontend ne doit pas accéder directement à la base de données.
4. Dans l'arborescence, où se trouve le fichier qui gère les mots de passe et les jetons ? Et celui qui lance les trois briques d'un coup ?
5. Remets dans l'ordre les étapes du flux quand un utilisateur demande la liste des repas (frontend → backend → base → retour).
6. Pour chaque outil de la stack (React+Vite, FastAPI, PostgreSQL, Leaflet, Docker), dis en quelques mots à quoi il sert.
