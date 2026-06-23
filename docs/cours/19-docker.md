## Module 19 — Docker, Docker Compose et le déploiement

Tu as construit, au fil des modules, une vraie application : un backend FastAPI, une base PostgreSQL, un frontend React. Sur ta machine, tout fonctionne. Mais le jour où tu veux que cela tourne ailleurs — sur l'ordinateur d'un collègue, ou sur un serveur en ligne — tout se complique. Ce module explique l'outil qui résout exactement ce problème : **Docker**.

### Le problème « ça marche chez moi »

Imagine que tu donnes ton projet à un ami pour qu'il l'essaie. Chez toi, c'est parfait. Chez lui, rien ne démarre : il n'a pas la bonne version de Python, il lui manque PostgreSQL, sa version de Node n'est pas la même, une bibliothèque refuse de s'installer. Tu passes deux heures au téléphone, et la fameuse phrase tombe : « pourtant, ça marche chez moi ! ».

> 💡 **Concept**
> Le problème « **ça marche chez moi** » vient du fait qu'une application dépend de tout son **environnement** : version du langage, bibliothèques installées, système d'exploitation, variables de configuration. Si l'environnement diffère, le comportement diffère.

**Analogie.** C'est comme donner une recette de cuisine sans préciser le four. Chez toi, le four chauffe vite ; chez ton ami, il est plus lent : le gâteau est raté, alors que la recette est identique. Ce qui manque, ce n'est pas la recette, c'est **le même four**.

**Pourquoi c'est important.** Une application n'est pas seulement son code : c'est le code **plus** tout ce dont il a besoin pour s'exécuter. Tant qu'on ne sait pas emporter cet environnement avec le code, on ne peut pas garantir que ça marchera ailleurs.

### Image et conteneur

Docker répond à ce problème en **emballant** l'application avec son environnement complet.

> 💡 **Concept**
> Une **image** est un paquet figé qui contient tout le nécessaire pour exécuter une application : le système de base, le langage, les bibliothèques, le code. Un **conteneur** est une **instance en cours d'exécution** d'une image.

**Analogie.** L'image est un **plat surgelé** : préparé une fois, emballé, identique partout. Le conteneur, c'est ce plat **réchauffé et servi dans l'assiette** : prêt à être consommé. À partir d'une seule image, on peut lancer autant de conteneurs qu'on veut, comme on réchauffe plusieurs barquettes du même plat surgelé.

**Pourquoi c'est puissant.** Comme l'image contient déjà la bonne version de Python et toutes les bibliothèques, elle se comporte **exactement de la même façon** sur ta machine, sur celle de ton ami et sur un serveur. L'environnement voyage **avec** le code.

### Machine virtuelle ou conteneur ?

Avant Docker, pour isoler une application, on utilisait souvent une **machine virtuelle** (VM).

> 💡 **Concept**
> Une **machine virtuelle** simule un ordinateur entier, avec son propre système d'exploitation complet, au-dessus du tien. Un **conteneur**, lui, partage le système de la machine hôte et n'embarque que ce qui est propre à l'application.

**Analogie.** Une VM, c'est construire une **maison entière** dans ton jardin pour héberger un invité : fondations, murs, plomberie, le tout en double. Un conteneur, c'est lui aménager une **chambre privée** dans ta maison : il a son espace isolé, mais partage les murs et la plomberie déjà là.

**Pourquoi on préfère souvent les conteneurs.** Ils sont bien plus **légers** (pas de système complet à dupliquer), démarrent en quelques secondes, et on peut en faire tourner beaucoup sur une même machine. C'est ce qui les rend idéaux pour une application découpée en plusieurs services comme la nôtre.

### Le registre d'images

> 💡 **Concept**
> Un **registre d'images** (*registry*) est un dépôt en ligne où l'on publie et télécharge des images Docker. Le plus connu est **Docker Hub**.

**Analogie.** C'est le **supermarché des plats surgelés**. Quand tu écris `FROM python:3.12-slim`, Docker va « faire les courses » : il télécharge depuis le registre une image officielle de Python toute prête, plutôt que de l'installer toi-même morceau par morceau.

### Le Dockerfile : la recette de l'image

Pour fabriquer notre propre image, on écrit un **Dockerfile** : un fichier qui décrit, étape par étape, comment construire l'image.

> 💡 **Concept**
> Un **Dockerfile** est une **recette** : une suite d'instructions que Docker exécute dans l'ordre pour produire une image. Chaque instruction crée une **couche** (*layer*) empilée sur la précédente.

Voici le Dockerfile du **backend** (`backend/Dockerfile`), commenté ligne à ligne.

```dockerfile
FROM python:3.12-slim
# On part d'une image officielle de Python 3.12, version "slim" (allégée).
# C'est notre fondation : un mini-Linux avec Python déjà installé.

WORKDIR /app
# Définit le dossier de travail dans le conteneur. Les commandes suivantes
# s'exécutent ici, et notre code y sera rangé.

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
# Deux réglages Python utiles en conteneur :
# - PYTHONDONTWRITEBYTECODE : ne pas créer de fichiers .pyc (inutiles ici).
# - PYTHONUNBUFFERED : afficher les logs tout de suite, sans les mettre en attente.

COPY requirements.txt .
# On copie D'ABORD le seul fichier qui liste les dépendances.

RUN pip install --no-cache-dir -r requirements.txt
# On installe les bibliothèques (FastAPI, SQLAlchemy, etc.).

COPY . .
# On copie ENSUITE tout le reste du code du backend.

EXPOSE 8000
# Documente que l'application écoute sur le port 8000 (indicatif).

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
# Commande lancée au démarrage du conteneur : Uvicorn sert notre app FastAPI.
# host 0.0.0.0 = écouter sur toutes les interfaces, pour être joignable de l'extérieur.
```

Et celui du **frontend** (`frontend/Dockerfile`) :

```dockerfile
FROM node:20-alpine
# Image officielle de Node.js 20, variante "alpine" (très légère).

WORKDIR /app

COPY package.json ./
# On copie d'abord la liste des dépendances du projet React.

RUN npm install
# Installe les paquets (React, Vite, axios, Leaflet...).

COPY . .
# Puis on copie le reste du code du frontend.

EXPOSE 5173
# Port du serveur de développement Vite.

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
# Démarre Vite en écoutant sur toutes les interfaces.
```

#### L'astuce du cache

Tu as peut-être remarqué un détail répété dans les deux Dockerfiles : on copie `requirements.txt` (ou `package.json`) **avant** le reste du code. Ce n'est pas un hasard.

> 💡 **Concept**
> Docker garde en **cache** chaque couche d'une image. Lors d'une reconstruction, tant qu'une instruction et ses fichiers n'ont pas changé, Docker **réutilise** la couche en cache au lieu de la refaire.

**Analogie.** C'est comme préparer une pâte à l'avance. Tant que la recette de la pâte ne change pas, tu la ressors du frigo ; tu ne la repétris pas à chaque gâteau. Seul ce qui a changé est refait.

**Pourquoi cet ordre précis.** Le code change tout le temps ; la liste des dépendances, rarement. En copiant d'abord `requirements.txt` puis en installant, l'étape coûteuse `pip install` est mise en cache. Tant que tu ne touches pas aux dépendances, modifier ton code ne déclenche **pas** une réinstallation complète. Tes reconstructions passent de plusieurs minutes à quelques secondes.

> ⚠️ **Piège courant**
> Si tu mets `COPY . .` **avant** l'installation des dépendances, la moindre modification d'un fichier de code invalide le cache et force Docker à tout réinstaller. L'ordre des instructions a un impact direct sur la vitesse.

### Docker Compose : orchestrer plusieurs conteneurs

Notre application n'est pas un seul conteneur : il en faut **trois** (base, backend, frontend), qui doivent démarrer dans le bon ordre et se parler. Les lancer un par un à la main serait fastidieux et fragile. C'est le rôle de **Docker Compose**.

> 💡 **Concept**
> **Docker Compose** décrit, dans un seul fichier `docker-compose.yml`, l'ensemble des conteneurs (appelés **services**) d'une application, leur configuration et leurs liens. Une seule commande les lance tous ensemble.

**Analogie.** Si un Dockerfile est la recette d'un plat, Docker Compose est le **menu complet du repas** : il décrit l'entrée, le plat et le dessert, dans quel ordre les servir et comment ils s'accordent. Le chef d'orchestre, pas le musicien.

Voici notre `docker-compose.yml`, service par service.

```yaml
services:
  # --- Base de données PostgreSQL ---
  db:
    image: postgres:16-alpine   # On utilise une image officielle toute prête.
    environment:
      # Variables lues depuis le fichier .env (jamais écrites en dur ici).
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes:
      - postgres_data:/var/lib/postgresql/data   # Persistance des données.
    ports:
      - "5432:5432"             # Accès à la base depuis la machine hôte.
    healthcheck:
      # Test régulier : la base répond-elle ? Le backend l'attendra.
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 5s
      timeout: 5s
      retries: 5
```

#### Les variables d'environnement et la substitution `${...}`

Dans le bloc `environment`, on ne met pas le mot de passe en clair : on écrit `${POSTGRES_PASSWORD}`. Docker Compose remplace cette expression par la valeur trouvée dans le fichier `.env` à côté.

> 💡 **Concept**
> Une **variable d'environnement** est un réglage fourni au programme **depuis l'extérieur**, au lieu d'être écrit dans le code. La syntaxe `${NOM}` dit à Compose : « va chercher la valeur de `NOM` dans le `.env` ».

**Analogie.** C'est un **post-it** collé sur le frigo plutôt qu'un mot gravé dans le mur. On peut le changer sans toucher au mur (le code), et chaque cuisine peut avoir son propre post-it (mot de passe différent en développement et en production).

**Pourquoi c'est essentiel.** Les secrets (mots de passe, clés) ne doivent **jamais** finir dans le code versionné. Le `.env` n'est pas mis sur Git ; le `.env.example` sert de modèle documenté. Chaque environnement fournit ses propres valeurs.

#### Les ports « hôte:conteneur »

`ports: - "5432:5432"` relie un port de **ta machine** à un port **du conteneur**.

> 💡 **Concept**
> Dans `"hôte:conteneur"`, le nombre de **gauche** est le port sur ta machine, celui de **droite** le port à l'intérieur du conteneur. Le premier rend le second accessible de l'extérieur.

**Analogie.** Un conteneur est un appartement aux fenêtres fermées. Publier un port, c'est ouvrir **une** fenêtre donnant sur la rue. Tant que tu n'ouvres pas la fenêtre, personne dehors ne peut entrer.

#### Les volumes : la persistance des données

`volumes: - postgres_data:/var/lib/postgresql/data` rattache un espace de stockage durable au dossier où PostgreSQL range ses données.

> 💡 **Concept**
> Un **conteneur est jetable** : quand on le supprime, tout ce qu'il contenait disparaît. Un **volume** est un espace de stockage qui **survit** à la disparition du conteneur.

**Analogie.** Le conteneur est un bureau temporaire ; le volume, un **coffre-fort** dans le couloir. Si on démolit le bureau, le coffre — et son contenu — reste. Sans volume, redémarrer la base effacerait tous les comptes et tous les repas.

Passons au **backend** :

```yaml
  # --- Backend FastAPI ---
  backend:
    build: ./backend            # Construit l'image depuis backend/Dockerfile.
    depends_on:
      db:
        condition: service_healthy   # Démarre quand la base est PRÊTE.
    environment:
      POSTGRES_HOST: db         # Le backend joint la base par son NOM de service.
      JWT_SECRET_KEY: ${JWT_SECRET_KEY}
      # ... (autres variables JWT et CORS, lues depuis le .env)
    ports:
      - "8000:8000"             # API joignable sur http://localhost:8000
    volumes:
      - ./backend:/app          # Monte le code local DANS le conteneur.
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### `depends_on` + `healthcheck` : attendre que la base soit prête

On ne veut pas que le backend tente de se connecter à une base pas encore démarrée. Le `healthcheck` du service `db` teste régulièrement (`pg_isready`) si la base répond ; le `depends_on` du backend, avec `condition: service_healthy`, dit : « attends que `db` soit déclaré **en bonne santé** avant de me lancer ».

> 💡 **Concept**
> Un **healthcheck** est un test de bonne santé répété d'un service. Combiné à `depends_on`, il permet de démarrer les services **dans le bon ordre**, et pas seulement « l'un après l'autre ».

**Analogie.** Au restaurant, le serveur n'apporte pas le plat tant que le cuisinier n'a pas dit « c'est prêt ! ». Le healthcheck, c'est ce « c'est prêt ! ».

> ⚠️ **Piège courant**
> `depends_on` **sans** healthcheck attend seulement que le conteneur soit *lancé*, pas que le service à l'intérieur soit *prêt à répondre*. PostgreSQL met quelques secondes à s'initialiser : sans healthcheck, le backend peut démarrer trop tôt et échouer à se connecter.

#### `POSTGRES_HOST: db` : les services s'appellent par leur nom

Pourquoi le backend joint-il la base avec l'adresse `db`, et non `localhost` ?

> 💡 **Concept**
> Docker Compose crée un **réseau privé** entre les services. Chacun y est joignable par son **nom de service**. Le backend atteint la base via le nom `db`, qui joue le rôle d'adresse.

**Analogie.** C'est un **interphone d'immeuble** : tu n'appuies pas sur une adresse postale, tu appuies sur le nom « Appartement DB ». Tant qu'on est dans le même immeuble (le réseau Compose), on s'appelle par son nom.

#### `./backend:/app` + `--reload` : le rechargement à chaud

Le volume `./backend:/app` **monte** ton dossier de code local à l'intérieur du conteneur. Du coup, modifier un fichier sur ta machine modifie aussi celui vu par le conteneur. Et comme la `command` ajoute `--reload`, Uvicorn surveille ces fichiers et **redémarre tout seul** à chaque changement.

> 💡 **Concept**
> Un volume de type `./dossier:/chemin` est un **montage** : il fait apparaître un dossier de ta machine dans le conteneur, **en direct**. Associé à `--reload`, il offre le **rechargement à chaud** pendant le développement.

**Analogie.** Plutôt que de réimprimer tout un livre à chaque correction, tu poses une **vitre transparente** sur tes pages : ce que tu écris dessous apparaît immédiatement au-dessus. Pas besoin de reconstruire l'image à chaque ligne de code.

Enfin le **frontend** :

```yaml
  # --- Frontend React (Vite) ---
  frontend:
    build: ./frontend
    depends_on:
      - backend                 # Forme courte : démarre après le backend.
    ports:
      - "5173:5173"
    volumes:
      - ./frontend:/app         # Montage du code pour le rechargement à chaud.
      - /app/node_modules       # Volume ANONYME : protège les node_modules.

volumes:
  postgres_data:                # Déclaration du volume nommé de la base.
```

#### Le volume anonyme `/app/node_modules`

Ce deuxième volume mérite une explication. On a monté `./frontend:/app`, donc le `/app` du conteneur reflète ton dossier local. Or sur ta machine, `node_modules` peut être absent ou différent. Sans précaution, ce montage écraserait les `node_modules` installés **dans** l'image au moment du `npm install`.

> 💡 **Concept**
> Un **volume anonyme** sur `/app/node_modules` « réserve » ce sous-dossier pour le conteneur : il **n'est pas** écrasé par le montage du dossier local. On garde ainsi les dépendances installées dans l'image.

**Analogie.** Tu as posé la vitre transparente sur le bureau (le montage), mais tu glisses une **plaque opaque** juste sous l'emplacement des dépendances : à cet endroit précis, c'est la version du conteneur qui reste visible, pas celle (peut-être vide) de ta machine.

### Les commandes clés

Une fois le `docker-compose.yml` en place, tout se pilote en quelques commandes, depuis la racine du projet.

```bash
# Construit les images puis lance les trois services ensemble.
docker compose up --build

# Applique les migrations Alembic dans le conteneur backend
# (crée/met à jour les tables de la base).
docker compose exec backend alembic upgrade head

# Remplit la base avec des données d'exemple (script seed.py).
docker compose exec backend python seed.py

# Affiche, en continu, les logs du backend (pratique pour déboguer).
docker compose logs -f backend

# Arrête et supprime les conteneurs (mais GARDE le volume des données).
docker compose down

# Idem, mais supprime AUSSI les volumes : la base est remise à zéro.
docker compose down -v
```

> ⚠️ **Piège courant**
> `docker compose down -v` efface le volume `postgres_data`, donc **toutes** les données de la base. C'est parfait pour repartir propre, dangereux par mégarde. Sans le `-v`, tes données sont conservées entre deux démarrages.

La commande `exec` exécute une commande **à l'intérieur** d'un conteneur déjà lancé. C'est ainsi qu'on applique les migrations ou qu'on remplit la base, sans avoir besoin d'installer Python ou Alembic sur ta propre machine : tout vit dans le conteneur.

### Un mot sur la mise en production : HTTPS et reverse proxy

En développement, on travaille en HTTP sur `localhost`, ce qui est sans risque. En production, l'application est exposée sur Internet : il faut chiffrer les échanges avec **HTTPS**.

> 💡 **Concept**
> Un **reverse proxy** est un serveur placé **devant** ton application : il reçoit les requêtes du public, gère le **HTTPS** (chiffrement), puis transmet la requête au bon service interne. **NGINX** est le reverse proxy le plus répandu.

**Analogie.** C'est le **réceptionniste** d'un grand hôtel. Les visiteurs ne vont pas frapper directement à chaque chambre : ils s'adressent à l'accueil, qui vérifie tout (la sécurité, l'identité) et oriente vers la bonne porte. Le backend et le frontend restent à l'abri, derrière l'accueil.

Notre dépôt fournit un exemple commenté dans `deploy/nginx.https.example.conf`. On y trouve une règle qui redirige tout le trafic HTTP vers HTTPS, et surtout l'en-tête **HSTS** :

```nginx
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
```

> 💡 **Concept**
> **HSTS** (*HTTP Strict Transport Security*) est une consigne envoyée au navigateur : « à partir de maintenant, n'utilise **que** HTTPS pour ce site, jamais HTTP ». Cela protège contre les tentatives de rétrograder la connexion vers du non chiffré.

Le même fichier montre comment transmettre correctement les connexions **WebSocket** du chat à travers le proxy (les en-têtes `Upgrade` et `Connection`), un détail indispensable pour que le chat temps réel continue de fonctionner en production.

### ✅ Ce qu'il faut retenir

- Le problème **« ça marche chez moi »** vient de la différence d'**environnement** ; Docker le résout en emballant code **et** environnement ensemble.
- Une **image** est un paquet figé (le plat surgelé) ; un **conteneur** est une image en cours d'exécution (le plat réchauffé et servi).
- Un **conteneur** partage le système de l'hôte : il est bien plus léger qu'une **machine virtuelle** qui simule un ordinateur entier.
- Un **Dockerfile** est la recette d'une image ; copier `requirements.txt`/`package.json` **avant** le code exploite le **cache** et accélère énormément les reconstructions.
- **Docker Compose** orchestre plusieurs **services** dans un seul fichier ; les services se joignent par leur **nom** (`POSTGRES_HOST: db`) sur un réseau privé.
- Les **variables d'environnement** `${...}` viennent du `.env` (secrets hors du code) ; les **ports** `"hôte:conteneur"` exposent un service.
- Un **volume nommé** (`postgres_data`) assure la **persistance** ; un montage `./code:/app` + `--reload` offre le **rechargement à chaud** ; le volume **anonyme** `/app/node_modules` protège les dépendances de l'image.
- `depends_on` + **healthcheck** garantissent que la base est **prête** avant le backend.
- Commandes clés : `docker compose up --build`, `... exec backend alembic upgrade head`, `... exec backend python seed.py`, `... logs -f backend`, `... down` (et `-v` pour tout effacer).
- En production, un **reverse proxy** comme **NGINX** termine le **HTTPS** devant l'application et ajoute des en-têtes comme **HSTS**.

### 📝 Exercices de révision

1. Explique, à un ami non technicien, la différence entre une **image** et un **conteneur** avec une analogie de ton choix.
2. Pourquoi copie-t-on `requirements.txt` **avant** le code dans le Dockerfile du backend ? Que se passerait-il dans l'ordre inverse ?
3. Dans `"5432:5432"`, à quoi correspond chaque nombre ? Que représenterais-tu si tu écrivais `"5433:5432"` ?
4. Le service backend utilise `POSTGRES_HOST: db`. Pourquoi `db` et non `localhost` ? Qu'est-ce qui rend ce nom utilisable comme adresse ?
5. Quelle est la différence entre le volume `postgres_data:/var/lib/...` et le volume anonyme `/app/node_modules` ? À quoi sert chacun ?
6. Pourquoi `depends_on` seul ne suffit-il pas, et qu'apporte le **healthcheck** ? Donne le scénario qui échoue sans lui.
7. Tu veux remettre la base totalement à zéro. Quelle commande utilises-tu, et quel risque comporte-t-elle ?
8. En production, quel est le rôle du **reverse proxy NGINX**, et que fait l'en-tête **HSTS** côté navigateur ?
