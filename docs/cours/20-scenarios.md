## Module 20 — Scénarios de bout en bout (tout relier)

Tu as étudié chaque pièce séparément : le frontend React, le backend FastAPI, la base de données, les jetons JWT, les WebSockets. Ce module fait l'inverse : il **suit le parcours complet** d'une action utilisateur, du clic dans le navigateur jusqu'à la base de données, et retour. À chaque scénario, on cite les **vrais fichiers** et les **vraies routes** du projet, pour que tu voies comment tout s'emboîte.

> 💡 **Concept**
> Une application web est une **chaîne** : frontend → backend → base de données, puis le chemin inverse pour la réponse. Comprendre un scénario, c'est savoir quel maillon fait quoi, et dans quel ordre.

### Scénario 1 — Je m'inscris (création de compte)

```
[Register.jsx]
   │ register({nom, email, password})
   ▼
[AuthContext.register] ──POST /auth/register──► [routers/auth.py: register()]
                                                     │ hash bcrypt + INSERT
                                                     ▼
                                                 [table users]
[AuthContext.login] ──POST /auth/login────────► [auth.py: login()] ──► JWT
   ▼
[localStorage: token]  ──GET /auth/me──► profil chargé
```

**Déroulé détaillé :**

1. L'utilisateur remplit le formulaire de `frontend/src/pages/Register.jsx` (nom, email, mot de passe ≥ 8 caractères) et clique sur « Créer mon compte ».
2. `handleSubmit` appelle `register({ nom, email, password })`, fourni par `AuthContext` (`frontend/src/context/AuthContext.jsx`).
3. `register` envoie un **POST `/auth/register`** via `api` (notre instance axios de `api/client.js`).
4. Côté backend, `register()` dans `backend/app/routers/auth.py` reçoit le corps validé par le schéma `UserCreate`. Il vérifie d'abord qu'aucun compte n'existe avec cet email (sinon **400**).
5. Le mot de passe est **haché** par `hash_password()` (`app/security.py`, bcrypt avec sel) : on ne stocke **jamais** le mot de passe en clair. L'utilisateur est créé puis inséré (`db.add` + `db.commit`).
6. La réponse est sérialisée en `UserRead`, qui **n'expose pas** le hash. Code **201 Created**.
7. De retour dans `Register.jsx`, on enchaîne **immédiatement** avec `login(email, password)` : c'est la **connexion automatique** après inscription.
8. `login` poste sur **`/auth/login`**, récupère le jeton, le range dans `localStorage`, puis appelle `fetchMe()` (**GET `/auth/me`**) pour charger le profil. Enfin `navigate('/meals')`.

> 💡 **Concept**
> L'inscription crée le compte ; la connexion automatique qui suit récupère un **jeton JWT** et charge le profil. L'utilisateur a l'impression d'une seule action, mais trois requêtes s'enchaînent.

### Scénario 2 — Je me connecte

```
[Login.jsx] ──login(email, pwd)──► [AuthContext.login]
                                        │ POST /auth/login
                                        ▼
                            [auth.py: login()] ── verify_password ──► create_access_token
                                        │ renvoie {access_token}
                                        ▼
                       [localStorage.token] ──GET /auth/me──► [auth.py: read_me]
```

**Déroulé détaillé :**

1. Dans `frontend/src/pages/Login.jsx`, l'utilisateur saisit email + mot de passe et soumet le formulaire.
2. `handleSubmit` appelle `login(email, password)` du contexte.
3. `login` envoie **POST `/auth/login`** avec `{ email, password }`.
4. Côté backend (`auth.py: login()`), on cherche l'utilisateur par email, puis on vérifie le mot de passe avec `verify_password()` (bcrypt compare le mot de passe saisi à l'empreinte stockée).
5. Détail de sécurité : que l'email soit inconnu ou que le mot de passe soit faux, on renvoie **le même message** « Email ou mot de passe incorrect » (**401**), pour ne pas révéler quels emails existent.
6. Si tout est valide, `create_access_token(subject=str(user.id))` (`app/security.py`) forge un **JWT** signé contenant `sub` (l'id) et `exp` (l'expiration). La réponse est `{ access_token }`.
7. `login` range le jeton dans `localStorage` (`setItem('token', ...)`) puis met à jour l'état React (`setToken`).
8. `fetchMe()` appelle **GET `/auth/me`**. Cette route est **protégée** : `read_me()` dépend de `get_current_user`, qui valide le jeton et renvoie l'utilisateur. Le profil est stocké, et on redirige vers `/meals`.

> ⚠️ **Piège courant**
> Le jeton vit dans `localStorage` : il **survit** au rechargement de la page. C'est pourquoi, au démarrage, `AuthContext` relance `fetchMe()` si un jeton est présent. Mais un jeton **expiré** fait échouer `/auth/me` : le `.catch(() => logout())` nettoie alors la session.

### Scénario 3 — J'affiche la liste des repas

```
[ProtectedRoute] ── token ? ──► [MealList.jsx useEffect]
                                      │ GET /meals
                  intercepteur axios ─┤ ajoute "Authorization: Bearer <token>"
                                      ▼
                        [meals.py: list_meals()] ── get_current_user (valide JWT)
                                      │ enrichit chaque repas :
                                      │ est_cuisinier / est_inscrit / complet
                                      ▼
                              [cartes affichées]
```

**Déroulé détaillé :**

1. La route `/meals` est protégée par `frontend/src/components/ProtectedRoute.jsx` : sans jeton, l'utilisateur est renvoyé vers `/login`.
2. `frontend/src/pages/MealList.jsx` déclenche, dans un `useEffect` au montage, un **GET `/meals`**.
3. L'**intercepteur** de `api/client.js` ajoute automatiquement l'en-tête `Authorization: Bearer <token>` à la requête sortante : pas besoin de le faire à la main à chaque appel.
4. Côté backend, `list_meals()` (`routers/meals.py`) dépend de `get_current_user` (`app/dependencies.py`), qui décode et valide le JWT.
5. La route récupère tous les repas (triés par date), puis **enrichit** chaque repas pour l'utilisateur courant : `est_cuisinier` (il est l'auteur), `est_inscrit` (il figure dans les inscriptions), `complet` (`places_restantes <= 0`), et le compteur `nombre_inscrits`.
6. Le frontend reçoit la liste et l'affiche en cartes. Les filtres « Tous / Mes repas / Inscrit / Disponibles » s'appuient justement sur ces drapeaux enrichis, et le badge de chaque carte (« Votre repas », « Inscrit », « Complet ») aussi.

> 💡 **Concept**
> Le backend **enrichit** les données : il ne renvoie pas seulement les repas bruts, mais leur statut **par rapport à l'utilisateur connecté**. C'est ce qui permet au frontend d'afficher le bon badge sans recalculer quoi que ce soit.

### Scénario 4 — Je crée un repas

```
[MealCreate.jsx] + [LocationPicker.jsx]
        │ géocodage (Nominatim) → lat/lon
        ▼ POST /meals  (titre, date, lat/lon, prix, max, allergènes...)
[meals.py: create_meal()] ── get_current_user
        │ cuisinier_id = current_user.id ; INSERT
        ▼
   [table meals] → navigate(`/meals/{id}`)
```

**Déroulé détaillé :**

1. Dans `frontend/src/pages/MealCreate.jsx`, l'utilisateur remplit le formulaire. Pour le lieu, le composant `frontend/src/components/LocationPicker.jsx` propose deux moyens : taper une **adresse** (géocodage direct via Nominatim/OpenStreetMap → coordonnées) ou **cliquer sur la carte** (géocodage inverse → adresse).
2. Le lieu choisi remonte au parent via `onChange`, qui met à jour `latitude`/`longitude` dans l'état du formulaire.
3. À la soumission, `handleSubmit` vérifie d'abord qu'un lieu a bien été défini (sinon message d'erreur), convertit les champs (prix en nombre, listes d'allergènes/régimes), puis envoie un **POST `/meals`**.
4. Côté backend, `create_meal()` (`routers/meals.py`) dépend de `get_current_user`. Point clé : `cuisinier_id = current_user.id` — **l'auteur du repas devient automatiquement le cuisinier**. Le client n'a pas à (et ne peut pas) le choisir.
5. Le repas est inséré (`db.add` + `db.commit`), la réponse est un `MealRead` avec l'`id` généré. Code **201**.
6. Le frontend redirige avec `navigate(`/meals/${res.data.id}`)` vers la page détail du repas tout juste créé.

> 💡 **Concept**
> Le **géocodage** traduit une adresse lisible en coordonnées (latitude/longitude) que la base sait stocker et qu'une carte sait afficher. Le sens inverse (coordonnées → adresse) est le **géocodage inverse**.

> ⚠️ **Piège courant**
> Le lien cuisinier ↔ repas est posé **côté serveur** (`cuisinier_id = current_user.id`), jamais d'après une donnée envoyée par le client. C'est une règle de sécurité : on ne fait pas confiance au navigateur pour décider qui est l'auteur.

### Scénario 5 — Je m'inscris à un repas

```
[MealDetail.jsx] bouton "S'inscrire"
        │ POST /meals/{id}/register
        ▼
[meals.py: register_to_meal()] ── get_current_user
        │ 4 vérifs : repas existe ? pas le cuisinier ? pas déjà inscrit ? pas complet ?
        ▼ INSERT Registration(statut="confirmee")
   [table registrations] → load() recharge le détail → répartition recalculée
```

**Déroulé détaillé :**

1. Sur la page détail (`frontend/src/pages/MealDetail.jsx`), l'utilisateur clique sur le bouton d'inscription, ce qui déclenche un **POST `/meals/:id/register`**.
2. Côté backend, `register_to_meal()` (`routers/meals.py`) applique une série de **vérifications / cas limites** avant d'inscrire :
   - le repas doit **exister** (sinon **404**) ;
   - le **cuisinier ne peut pas** s'inscrire à son propre repas (sinon **400**) ;
   - l'utilisateur ne doit **pas être déjà inscrit** (sinon **409 Conflict**) ;
   - le repas ne doit **pas être complet** : `len(inscriptions) >= nombre_max_convives` (sinon **409**).
3. Si tout passe, on crée une `Registration(convive_id, repas_id, statut="confirmee")` et on l'enregistre. Code **201**.
4. Le frontend appelle alors `load()`, qui refait un **GET `/meals/:id`**. La fonction `_build_detail()` du backend recalcule la **répartition des coûts** à la volée : `nombre_inscrits` augmente, `places_restantes` diminue, `cout_total = prix_par_personne × nombre_inscrits` est mis à jour.
5. L'affichage reflète immédiatement la nouvelle situation (places restantes, montants).

> 💡 **Concept**
> La **répartition des coûts** n'est pas stockée : elle est **calculée à la volée** à chaque consultation, à partir du prix par personne et du nombre d'inscrits du moment. Une donnée calculée n'a pas besoin d'être conservée.

### Scénario 6 — J'écris dans le chat

```
[Chat.jsx]
   │ 1. GET /meals/{id}/messages  (historique, REST)
   │ 2. ouvre WebSocket  ws://.../ws/meals/{id}/chat?token=<JWT>
   ▼ send({contenu})
[chat.py: chat()] ── valide JWT + is_participant
   │ persiste Message (INSERT) puis broadcast à TOUTE la salle
   ▼
[tous les Chat.jsx connectés] reçoivent le message en direct
```

**Déroulé détaillé :**

1. Quand la page détail affiche le chat, `frontend/src/components/Chat.jsx` charge d'abord l'**historique** via **GET `/meals/:id/messages`** (route REST de `routers/chat.py`, réservée aux participants).
2. Il ouvre ensuite une connexion **WebSocket** vers `ws/meals/:id/chat?token=<JWT>`. Le navigateur ne pouvant pas envoyer d'en-tête `Authorization` sur un WebSocket, le jeton passe **dans l'URL**.
3. Côté backend (`chat.py: chat()`), **avant** d'accepter la connexion, on décode le jeton, on vérifie que l'utilisateur existe, que le repas existe, et qu'il est **participant** (`is_participant`). Sinon la connexion est refusée (`close(4403)`).
4. La connexion acceptée rejoint la **salle** du repas (le `ConnectionManager` regroupe les connexions par `meal_id`).
5. L'utilisateur tape un message ; `Chat.jsx` l'envoie via le WebSocket (sans l'afficher localement : il reviendra par la diffusion).
6. Le serveur **persiste** le message dans la table `Message`, construit une charge utile (id, contenu, horodatage, auteur), puis le **diffuse** (`broadcast`) à **toutes** les connexions de la salle.
7. Chaque `Chat.jsx` connecté reçoit l'événement `onmessage`, et ajoute le message à sa liste (avec un anti-doublon sur l'`id`). Tous les participants le voient **en direct**.

> 💡 **Concept**
> Le chat combine deux canaux : **REST** pour l'historique (une requête, une réponse) et **WebSocket** pour le temps réel (canal permanent bidirectionnel). Chaque message est à la fois **persisté** (pour l'historique) et **diffusé** (pour l'instantané).

### Scénario 7 — Je note quelqu'un après le repas

```
[RatingSection.jsx] (si isPast ET participant)
        │ POST /meals/{id}/ratings  {note_id, valeur, commentaire}
        ▼
[ratings.py: create_rating()] ── 6 règles (passé ? participant ? pas soi ? ...)
        │ INSERT Rating
        ▼
[ReputationBadge.jsx] ──GET /users/{id}/reputation──► AVG(valeur), COUNT(*)
        ▼  ★ moyenne (n avis)
```

**Déroulé détaillé :**

1. La section de notation `frontend/src/components/RatingSection.jsx` ne s'affiche que si le repas est **passé** (`isPast`) **et** que l'utilisateur en était **participant**. Le cuisinier note ses convives ; un convive note le cuisinier.
2. Le formulaire envoie un **POST `/meals/:id/ratings`** avec `{ note_id, valeur, commentaire }`.
3. Côté backend, `create_rating()` (`routers/ratings.py`) applique **6 règles** :
   - le repas doit avoir **eu lieu** (`date_heure` passée, sinon **400**) ;
   - le **noteur** doit être **participant** (`is_participant`, sinon **403**) ;
   - on ne se note **pas soi-même** (sinon **400**) ;
   - la **personne notée** doit aussi avoir participé (sinon **400**) ;
   - sens autorisé **cuisinier ⇄ convive** uniquement : le couple doit impliquer le cuisinier (deux convives ne se notent pas entre eux, sinon **400**) ;
   - **pas de doublon** (noteur, noté, repas), garanti aussi par une contrainte d'unicité en base (sinon **409**).
4. Si tout passe, la `Rating` est insérée. Le frontend recharge la liste (`load()`) et bloque côté UI les personnes déjà notées (« ✓ Vous avez déjà noté … »).
5. La **réputation** est ensuite **recalculée** à la demande : `frontend/src/components/ReputationBadge.jsx` appelle **GET `/users/:id/reputation`**, et `routers/users.py` calcule en base `func.avg(Rating.valeur)` (la moyenne) et `func.count(Rating.id)` (le nombre d'avis) pour cette personne. Le badge affiche « ★ moyenne (n avis) », ou « Pas encore d'avis » si le compte est zéro.

> 💡 **Concept**
> La **réputation** est **dérivée** des notes : ni stockée, ni dupliquée. À chaque consultation, le backend recalcule moyenne (`AVG`) et nombre (`COUNT`) directement depuis la table des notes. Une seule source de vérité.

> ⚠️ **Piège courant**
> Les contrôles côté frontend (cacher le formulaire si le repas n'est pas passé, masquer les personnes déjà notées) sont **du confort**, pas de la sécurité. La vraie protection est dans `create_rating()` : les 6 règles sont vérifiées **côté serveur**, qui seul a le dernier mot.

### Le fil conducteur des sept scénarios

En reprenant de la hauteur, les mêmes mécanismes reviennent dans chaque scénario :

- Le frontend (`pages/`, `components/`) déclenche une action ; l'instance axios de `api/client.js` et son **intercepteur** ajoutent le jeton.
- Le backend valide le jeton via `get_current_user` (sauf le WebSocket, qui le valide à la main), applique les **règles métier**, puis lit ou écrit en base.
- La base renvoie les données ; le backend les **enrichit** ou les **calcule** (statut utilisateur, répartition, réputation) avant de répondre.
- Le frontend met à jour son **state**, ce qui rafraîchit l'affichage.

> ✅ **À retenir**
> Une fonctionnalité n'est jamais « dans un seul fichier » : c'est une **collaboration** entre une page React, le client HTTP, une route protégée, des règles métier et une table. Savoir nommer chaque maillon, c'est savoir où chercher quand quelque chose ne marche pas.

### ✅ Ce qu'il faut retenir

- Toute action suit la **chaîne** frontend → backend → base, puis le retour ; chaque maillon a un rôle précis.
- L'**inscription** enchaîne trois requêtes (register, login, /auth/me) pour donner l'impression d'une action unique.
- Le **jeton JWT** est ajouté automatiquement par l'**intercepteur** axios ; il vit dans `localStorage` et survit au rechargement.
- Le backend **enrichit** les listes (`est_cuisinier`, `est_inscrit`, `complet`) pour que le frontend affiche le bon état sans recalcul.
- À la création d'un repas, **le serveur** fixe `cuisinier_id = current_user.id` : on ne fait pas confiance au client pour ça.
- L'inscription, la notation et les autres écritures sensibles sont protégées par des **vérifications côté serveur** (cas limites, codes 400/403/404/409) ; les contrôles frontend ne sont que du confort.
- Le **chat** mêle REST (historique) et **WebSocket** (temps réel) : chaque message est **persisté** puis **diffusé** à la salle.
- La **répartition** et la **réputation** sont **calculées à la volée** (jamais stockées) à partir des données existantes.

### 📝 Exercices de révision

1. Liste, dans l'ordre, les trois requêtes HTTP déclenchées lorsqu'un utilisateur crée son compte. Pourquoi le backend renvoie-t-il `UserRead` plutôt que l'utilisateur complet ?
2. À la connexion, pourquoi renvoie-t-on le **même** message d'erreur que l'email existe ou non ? Quel risque évite-t-on ?
3. Quand `MealList.jsx` appelle `GET /meals`, qui ajoute le jeton à la requête, et où ? Que renvoie le backend en plus des repas bruts ?
4. À la création d'un repas, qui décide qui est le cuisinier, et à quel endroit précis du code ? Pourquoi pas le client ?
5. Cite les quatre cas limites vérifiés par `register_to_meal()` et le code HTTP associé à chacun. Pourquoi recharge-t-on le détail ensuite ?
6. Pourquoi le jeton JWT du chat passe-t-il **dans l'URL** et non dans un en-tête ? Que se passe-t-il si l'utilisateur n'est pas participant ?
7. Décris comment la réputation d'un utilisateur est obtenue après une note. Est-elle stockée quelque part ? Justifie.
8. Choisis un scénario et explique pourquoi les contrôles côté frontend ne suffisent **pas** à garantir la règle métier.
