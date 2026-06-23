## Module 21 — Glossaire, quiz et pour aller plus loin

Voici le module de clôture. Il rassemble un **glossaire** de tous les termes croisés dans le cours, un **quiz** pour tester tes connaissances, un **projet fil rouge** d'améliorations à coder toi-même, et des pistes pour continuer à apprendre. Garde-le sous la main : c'est ton aide-mémoire.

### Glossaire

Définitions courtes et simples des termes du cours. À lire de haut en bas, ou à consulter quand un mot t'échappe.

| Terme | Définition simple |
| --- | --- |
| **Frontend** | La partie visible dans le navigateur (pages, boutons, formulaires). Ici, React. |
| **Backend** | La partie côté serveur : règles, calculs, accès à la base. Ici, FastAPI. |
| **Base de données** | L'endroit où sont rangées durablement les données (comptes, repas...). Ici, PostgreSQL. |
| **API** | L'ensemble des points d'entrée par lesquels le frontend parle au backend. |
| **HTTP** | Le protocole « question/réponse » du web : le client demande, le serveur répond. |
| **Requête / Réponse** | La requête est la question envoyée au serveur ; la réponse est ce qu'il renvoie. |
| **JSON** | Un format texte simple pour échanger des données structurées (`{ "clé": "valeur" }`). |
| **GET** | Verbe HTTP pour **lire** des données (ex. lister les repas). |
| **POST** | Verbe HTTP pour **créer** des données (ex. créer un repas, s'inscrire). |
| **PUT** | Verbe HTTP pour **modifier** une ressource existante. |
| **DELETE** | Verbe HTTP pour **supprimer** une ressource. |
| **Route** | L'association d'un verbe et d'un chemin (ex. `GET /meals`) à une fonction du backend. |
| **Routeur** | Un fichier qui regroupe des routes proches (ex. `auth.py`, `meals.py`). |
| **Endpoint** | Le point d'accès précis d'une route (son URL + son verbe). |
| **ORM** | Outil qui fait correspondre objets du code et lignes de la base. Ici, SQLAlchemy. |
| **Modèle** | Une classe qui représente une table (ex. `User`, `Meal`). |
| **Schéma Pydantic** | Une classe qui décrit la **forme** des données entrantes/sortantes (validation). |
| **Migration** | Une étape versionnée qui fait évoluer la structure de la base. |
| **Alembic** | L'outil qui crée et applique les migrations pour SQLAlchemy. |
| **JWT** | Jeton signé prouvant l'identité de l'utilisateur sans session côté serveur. |
| **Hachage** | Transformer une donnée en empreinte **irréversible** (utilisé pour les mots de passe). |
| **bcrypt** | Algorithme de hachage de mots de passe, lent exprès et avec sel intégré. |
| **Sel (salt)** | Valeur aléatoire ajoutée avant le hachage pour rendre chaque empreinte unique. |
| **CORS** | Règle décidant quels sites web ont le droit d'appeler l'API. |
| **Middleware** | Code qui s'exécute autour de chaque requête (avant/après la route). |
| **Dépendance / Depends** | Élément que FastAPI fournit à une route (ex. la session DB, l'utilisateur courant). |
| **Injection de dépendances** | Mécanisme par lequel FastAPI « branche » ces dépendances automatiquement. |
| **Composant React** | Une brique d'interface réutilisable (ex. `Chat`, `ReputationBadge`). |
| **JSX** | Syntaxe mêlant HTML et JavaScript pour décrire l'affichage d'un composant. |
| **Props** | Données passées d'un composant parent à son enfant (ex. `mealId`). |
| **State (état)** | Données internes d'un composant qui, en changeant, redessinent l'affichage. |
| **useState** | Hook qui crée une variable d'état dans un composant. |
| **useEffect** | Hook qui exécute du code après l'affichage (ex. charger des données). |
| **useRef** | Hook qui garde une référence stable (ex. la connexion WebSocket, un élément DOM). |
| **useCallback** | Hook qui mémorise une **fonction** pour éviter de la recréer à chaque rendu. |
| **useMemo** | Hook qui mémorise un **résultat calculé** pour éviter de le recalculer inutilement. |
| **Hook** | Fonction `use...` qui donne accès aux fonctionnalités de React. |
| **Context** | Mécanisme pour partager des données (ex. l'utilisateur) sans les passer de parent en enfant. |
| **localStorage** | Petit espace de stockage du navigateur qui survit au rechargement (ex. le jeton). |
| **Intercepteur** | Code axios qui modifie chaque requête (ici, ajoute l'en-tête `Authorization`). |
| **SPA** | *Single Page Application* : une seule page HTML, la navigation se fait en JavaScript. |
| **WebSocket** | Canal permanent et bidirectionnel entre navigateur et serveur (temps réel). |
| **Broadcast** | Diffuser un même message à toutes les connexions d'une salle. |
| **PWA** | *Progressive Web App* : site installable, capable de fonctionner hors ligne. |
| **Service worker** | Script de fond qui met en cache et permet le fonctionnement hors ligne d'une PWA. |
| **Manifeste** | Fichier décrivant l'app PWA (nom, icône, couleurs) pour l'installation. |
| **Docker** | Outil qui emballe une application avec son environnement dans une image. |
| **Image** | Paquet figé contenant tout le nécessaire pour exécuter une application. |
| **Conteneur** | Instance en cours d'exécution d'une image. |
| **Docker Compose** | Outil orchestrant plusieurs conteneurs via un fichier `docker-compose.yml`. |
| **Volume** | Stockage durable qui survit à la suppression d'un conteneur (persistance). |
| **Variable d'environnement** | Réglage fourni de l'extérieur au programme (ex. mot de passe via `.env`). |
| **Vite** | Outil de développement/construction du frontend (serveur rapide + build). |
| **Bundler** | Outil qui regroupe les fichiers JS/CSS en paquets optimisés pour le navigateur. |
| **Leaflet** | Bibliothèque d'affichage de cartes interactives (utilisée pour le lieu des repas). |
| **Géocodage** | Convertir une adresse en coordonnées (latitude/longitude), et inversement. |
| **Clé primaire** | Colonne qui identifie de façon unique chaque ligne d'une table (souvent `id`). |
| **Clé étrangère** | Colonne qui pointe vers la clé primaire d'une autre table (un lien). |
| **Contrainte** | Règle imposée par la base (unicité, non-nul, lien valide...). |
| **Index** | Structure qui accélère les recherches sur une colonne. |
| **Healthcheck** | Test répété vérifiant qu'un service est bien prêt à répondre. |

### Quiz de révision

Réponds mentalement (ou par écrit) à chaque question, puis vérifie dans la section **Réponses** à la fin.

> 📝 **Exercice** — Réponds aux 20 questions sans regarder le corrigé, puis compte ton score. En dessous de 14/20, relis les modules concernés.

**1.** Quel verbe HTTP utilise-t-on pour **créer** un repas ?
- A) GET
- B) POST
- C) DELETE

**2.** Où le frontend range-t-il le jeton JWT pour qu'il survive au rechargement ?
- A) Dans une variable JavaScript ordinaire
- B) Dans `localStorage`
- C) Dans un fichier sur le serveur

**3.** À quoi sert l'**intercepteur** dans `api/client.js` ?
- A) À bloquer les requêtes trop lentes
- B) À ajouter automatiquement l'en-tête `Authorization` à chaque requête
- C) À traduire les réponses en français

**4.** Que stocke-t-on en base pour un mot de passe ?
- A) Le mot de passe en clair
- B) Le mot de passe chiffré, déchiffrable avec une clé
- C) Une empreinte irréversible (hachage bcrypt)

**5.** Pourquoi ajoute-t-on un **sel** avant de hacher un mot de passe ?
- A) Pour que deux mots de passe identiques donnent des empreintes différentes
- B) Pour accélérer le hachage
- C) Pour pouvoir retrouver le mot de passe d'origine

**6.** Dans un JWT, que contient le champ `sub` ?
- A) La date d'expiration
- B) L'identité de l'utilisateur (ici, son id)
- C) La signature

**7.** Que se passe-t-il si une route backend **oublie** `Depends(get_current_user)` ?
- A) Elle renvoie toujours une erreur 500
- B) Elle reste accessible sans jeton (non protégée)
- C) FastAPI refuse de démarrer

**8.** Que fait un **ORM** comme SQLAlchemy ?
- A) Il fait correspondre objets du code et lignes de la base
- B) Il dessine l'interface utilisateur
- C) Il chiffre les communications

**9.** À quoi sert une **migration** Alembic ?
- A) À déplacer le serveur d'un hébergeur à un autre
- B) À faire évoluer la structure de la base de façon versionnée
- C) À sauvegarder les données

**10.** Quel hook React exécute du code **après l'affichage**, par exemple pour charger des données ?
- A) `useState`
- B) `useEffect`
- C) `useRef`

**11.** Comment un composant enfant reçoit-il des données de son parent ?
- A) Par les **props**
- B) Par `localStorage`
- C) Par une migration

**12.** À quoi sert le **Context** d'authentification ?
- A) À styliser les boutons
- B) À partager l'utilisateur et le jeton partout sans les passer de parent en enfant
- C) À stocker les repas

**13.** Pourquoi le jeton du **chat WebSocket** passe-t-il dans l'URL (`?token=...`) ?
- A) Parce que c'est plus rapide
- B) Parce qu'un WebSocket de navigateur ne peut pas envoyer d'en-tête `Authorization`
- C) Parce que le jeton n'est pas secret

**14.** Que fait le serveur quand il reçoit un message de chat ?
- A) Il l'affiche seulement à l'expéditeur
- B) Il le persiste en base puis le diffuse (broadcast) à toute la salle
- C) Il l'ignore s'il n'est pas en GET

**15.** Comment est obtenue la **réputation** d'un utilisateur ?
- A) Elle est stockée dans une colonne et mise à jour à chaque note
- B) Elle est calculée à la volée avec `AVG` et `COUNT` sur les notes
- C) Elle est saisie manuellement par l'utilisateur

**16.** Dans le Dockerfile, pourquoi copier `requirements.txt` **avant** le code ?
- A) Pour exploiter le cache et éviter de réinstaller les dépendances à chaque changement de code
- B) Parce que l'ordre n'a aucune importance
- C) Pour réduire la taille de l'image de moitié

**17.** À quoi sert un **volume** Docker comme `postgres_data` ?
- A) À exposer un port
- B) À faire survivre les données à la suppression du conteneur
- C) À installer Python

**18.** Dans `docker-compose.yml`, pourquoi le backend joint-il la base avec `POSTGRES_HOST: db` ?
- A) `db` est l'adresse IP publique de la base
- B) Les services s'appellent par leur **nom** sur le réseau privé de Compose
- C) `db` est obligatoire dans toute base PostgreSQL

**19.** Que garantit un **healthcheck** combiné à `depends_on` ?
- A) Que le backend démarre quand la base est réellement **prête**
- B) Que la base ne tombe jamais en panne
- C) Que les données sont chiffrées

**20.** Qu'est-ce que le **géocodage** ?
- A) Chiffrer les coordonnées d'un utilisateur
- B) Convertir une adresse en coordonnées (et inversement)
- C) Compresser une image de carte

### Projet fil rouge : améliorations à coder soi-même

Voici sept améliorations **progressives**, de la plus simple à la plus ambitieuse. Pour chacune, on indique les fichiers à toucher **côté backend ET frontend**, mais **sans donner la solution** : à toi de t'inspirer du code existant. Note le motif récurrent : une donnée nouvelle traverse souvent **modèle → migration → schéma → route → composant**.

> 💡 **Concept**
> Ajouter une fonctionnalité revient presque toujours à suivre la **chaîne complète** : on touche un peu de chaque couche. Repère, pour chaque amélioration, à quel maillon tu interviens.

#### 1. Afficher le nombre de messages d'un repas (facile)

Montrer, sur chaque carte de la liste, combien de messages ont été échangés.
- **Backend** : dans `MealListItem` (`app/schemas/meal.py`), ajouter un champ `nombre_messages` ; dans `list_meals()` (`routers/meals.py`), le calculer (longueur de la relation messages, ou un `count`).
- **Frontend** : dans `MealList.jsx`, afficher ce nombre dans le bandeau de la carte, à côté du compteur d'inscrits.
- **Indice** : tu n'as pas besoin de migration ici, c'est une donnée **calculée**, pas une nouvelle colonne.

#### 2. Filtre de recherche par titre dans la liste (facile)

Ajouter un champ texte qui filtre les repas affichés selon leur titre.
- **Frontend uniquement** : dans `MealList.jsx`, ajouter un `useState` pour le texte saisi, un `<input>`, et filtrer `visibles` sur `m.titre` (en minuscules, avec `includes`).
- **Indice** : inspire-toi des filtres `FILTRES` déjà présents. Aucune route à modifier.

#### 3. Ajouter un champ « téléphone » au profil (moyen)

Permettre à l'utilisateur d'enregistrer un numéro de téléphone.
- **Backend** : ajouter la colonne `telephone` au modèle `User` (`app/models/user.py`) ; **créer une migration** Alembic (`alembic revision --autogenerate`) puis l'appliquer (`alembic upgrade head`) ; ajouter le champ dans les schémas `UserCreate` et `UserRead` (`app/schemas/user.py`) ; le prendre en compte dans `register()` (`routers/auth.py`).
- **Frontend** : ajouter un champ au formulaire de `Register.jsx` (et l'envoyer dans `register({...})`), puis l'afficher sur `UserProfile.jsx`.
- **Indice** : c'est l'exemple type de la chaîne **modèle → migration → schéma → route → formulaire**. Rends le champ optionnel pour ne pas casser les comptes existants.

#### 4. Permettre de modifier son profil (moyen)

Ajouter une page où l'utilisateur met à jour son nom et ses contraintes alimentaires.
- **Backend** : créer une route `PUT /users/me` dans `routers/users.py`, protégée par `get_current_user`, qui met à jour les champs fournis ; ajouter un schéma `UserUpdate`.
- **Frontend** : créer une page de modification (sur le modèle de `MealCreate.jsx`), pré-remplie depuis `useAuth().user`, qui poste les changements puis recharge le profil.
- **Indice** : regarde `update_meal()` (`routers/meals.py`) pour le motif `exclude_unset=True` (ne modifier que les champs envoyés).

#### 5. Afficher un avertissement « bientôt complet » (moyen)

Signaler visuellement les repas où il ne reste qu'une ou deux places.
- **Frontend principalement** : dans `MealList.jsx`, ajouter un badge si `m.places_restantes` vaut 1 ou 2. La donnée `places_restantes` est **déjà** renvoyée par le backend.
- **Indice** : aucune route à toucher ; c'est une question d'affichage conditionnel, comme les badges existants.

#### 6. Trier la liste des repas (moyen)

Ajouter un menu déroulant pour trier par date ou par prix.
- **Frontend** : dans `MealList.jsx`, un `useState` pour le critère, un `<select>`, et un tri de `visibles` (penser à `useMemo` pour éviter de retrier à chaque rendu).
- **Backend (variante)** : accepter un paramètre de requête `?tri=prix` dans `list_meals()` et adapter le `order_by`.
- **Indice** : commence par la version frontend (plus simple), puis tente la variante backend.

#### 7. Modérer le chat : limiter la longueur des messages (avancé)

Refuser les messages trop longs, des deux côtés.
- **Backend** : dans le WebSocket `chat()` (`routers/chat.py`), ignorer ou tronquer un `contenu` au-delà d'une limite (ex. 500 caractères) avant de le persister.
- **Frontend** : dans `Chat.jsx`, ajouter un `maxLength` à l'`<input>` et afficher le nombre de caractères restants.
- **Indice** : la validation côté backend est la vraie protection ; le frontend n'est qu'une aide visuelle (voir le piège des contrôles frontend, module 20).

> ⚠️ **Piège courant**
> Quand tu ajoutes une **colonne** (améliorations 3, 4), n'oublie **jamais** la migration Alembic. Modifier le modèle sans migrer laisse la base **désynchronisée** du code, et les requêtes échouent.

### Pour aller plus loin

Tu as maintenant une vue complète de l'application. Voici comment continuer.

- **La documentation interactive Swagger** : lance le backend et ouvre <http://localhost:8000/docs>. FastAPI y génère **automatiquement** une page listant toutes les routes, avec leurs schémas, et un bouton « Authorize » pour coller un jeton et **essayer les requêtes en direct**. C'est le meilleur terrain de jeu pour comprendre l'API sans écrire de code.

- **Le README pour l'installation** : le fichier `README.md` à la racine détaille l'installation pas à pas (outils sous Windows, lancement avec Docker `docker compose up --build`, ou en local avec `alembic upgrade head`, `uvicorn app.main:app --reload` et `npm run dev`). C'est le point de départ pour faire tourner le projet sur une nouvelle machine. Les comptes de démonstration y sont aussi indiqués (après `python seed.py`).

- **Des pistes d'apprentissage** pour la suite :
  - Écrire des **tests** : explore `backend/tests/` (`test_auth.py`, `test_meals.py`, `test_ratings.py`, `test_chat.py`) pour voir comment on vérifie le backend automatiquement, puis ajoute un test à chaque amélioration que tu codes.
  - Approfondir **React** : les hooks `useMemo`/`useCallback`, le découpage en composants, la gestion fine des erreurs.
  - Approfondir **FastAPI** : la pagination des listes, la gestion des erreurs, la documentation des schémas.
  - Approfondir **la base** : lire les migrations dans `backend/alembic/versions/` pour comprendre comment la structure a évolué.
  - Approfondir **le déploiement** : reprendre le module 19 et l'exemple `deploy/nginx.https.example.conf` pour tenter une mise en ligne réelle avec HTTPS.

> ✅ **À retenir**
> La meilleure façon de consolider ce cours est de **coder** : choisis une amélioration du fil rouge, suis la chaîne couche par couche, teste dans Swagger, et observe le résultat dans l'application. Chaque petite fonctionnalité ajoutée ancre durablement les concepts.

### Réponses du quiz

1 → **B** (POST) · 2 → **B** (`localStorage`) · 3 → **B** (ajoute `Authorization`) · 4 → **C** (empreinte bcrypt) · 5 → **A** (empreintes différentes) · 6 → **B** (l'identité/id) · 7 → **B** (route non protégée) · 8 → **A** (objets ↔ lignes) · 9 → **B** (structure versionnée) · 10 → **B** (`useEffect`) · 11 → **A** (les props) · 12 → **B** (partager utilisateur/jeton) · 13 → **B** (pas d'en-tête sur WebSocket) · 14 → **B** (persiste puis broadcast) · 15 → **B** (`AVG`/`COUNT` à la volée) · 16 → **A** (cache des dépendances) · 17 → **B** (persistance des données) · 18 → **B** (nom de service sur le réseau) · 19 → **A** (base réellement prête) · 20 → **B** (adresse ↔ coordonnées).

**Barème** : 18-20 excellent, tu maîtrises l'ensemble ; 14-17 bien, relis les points manqués ; moins de 14, reprends les modules correspondants avant le projet fil rouge.
