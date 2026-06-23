## Module 10 — FastAPI et les routeurs (le cœur de l'API)

Nous y voilà : c'est le module où l'on construit **le cerveau** de CuisineEnsemble. Jusqu'ici, nous avons préparé les tables de la base de données et les outils de sécurité. Maintenant, nous allons écrire la partie qui **reçoit les demandes** du frontend, **décide quoi faire**, et **renvoie une réponse**. Cette partie s'appelle l'**API**, et en Python on la construit avec un outil qui s'appelle **FastAPI**.

**Analogie de tout le module.** Imagine un grand restaurant. Le **serveur** prend les commandes à l'entrée et les distribue aux bons postes de la cuisine : un poste « entrées », un poste « plats », un poste « desserts ». Chaque poste sait faire UNE famille de choses. FastAPI, c'est l'organisation de cette cuisine, et les **routeurs** sont les postes spécialisés. Tout ce module consiste à comprendre comment les commandes arrivent et qui les traite.

### Qu'est-ce que FastAPI ? Et Uvicorn ? Et la doc « /docs » ?

**FastAPI** est une **bibliothèque** Python (un coffre à outils tout prêt) qui sert à fabriquer des **API web**. Une API, c'est un programme qui ne fabrique pas de jolies pages, mais qui répond à des **demandes** envoyées par d'autres programmes (ici, notre frontend React). Le frontend demande « donne-moi la liste des repas », et l'API répond avec des données.

> 💡 **Concept**
> Une *API* (« interface de programmation ») est un **guichet** : on lui envoie une demande précise, elle renvoie une réponse précise. L'utilisateur humain ne voit jamais l'API directement ; c'est le frontend qui lui parle.

Mais FastAPI tout seul ne sait pas **écouter** le réseau. Il a besoin d'un **serveur** pour cela : c'est **Uvicorn**. Uvicorn est un **serveur ASGI** (« Asynchronous Server Gateway Interface »). Retenez simplement : Uvicorn est le **standardiste téléphonique** qui décroche quand une demande arrive sur le port 8000, la transmet à FastAPI, attend la réponse, et la renvoie à l'appelant.

**Analogie.** FastAPI est le **chef cuisinier** (il sait quoi faire des commandes). Uvicorn est le **portier** qui ouvre la porte, fait entrer les clients et leur apporte les plats. Sans portier, le chef a beau être génial, personne ne peut entrer.

On lance le serveur en tapant une commande qui ressemble à `uvicorn app.main:app`. Cela veut dire : « Uvicorn, va chercher dans le fichier `main.py` l'objet qui s'appelle `app`, et fais-le écouter ».

Le mot **asynchrone** (le « A » de ASGI) signifie que le serveur peut gérer **plusieurs demandes en même temps** sans se bloquer. Pendant qu'une demande attend la base de données, le serveur peut en traiter une autre. C'est comme un serveur de restaurant qui, pendant que le four chauffe, va prendre la commande d'une autre table au lieu de rester planté à regarder le four.

**La doc automatique « /docs ».** Voici l'un des super-pouvoirs de FastAPI : il génère **tout seul** une page web qui décrit toute votre API. Si vous ouvrez `http://localhost:8000/docs` dans un navigateur, vous voyez la liste de toutes les routes, vous pouvez les essayer en cliquant, voir les champs attendus, etc. Cette page s'appelle **Swagger UI**.

> ✅ **À retenir**
> FastAPI = le cerveau qui décide. Uvicorn = le serveur qui écoute le réseau. `/docs` = une page de test générée automatiquement, super pratique pour vérifier que tout marche.

### Le fichier main.py : le point de départ de tout

Tout démarre dans `main.py`. C'est le fichier qu'Uvicorn ouvre en premier. Son rôle : **créer l'application** et **brancher** tous les morceaux. Lisons-le morceau par morceau.

#### Créer l'application

```python
app = FastAPI(
    title="CuisineEnsemble API",
    version="0.1.0",
    description="...",
)
```

On crée un objet `app` à partir de FastAPI. Les informations `title`, `version` et `description` ne changent pas le fonctionnement : elles servent à **décorer la page /docs** (le titre affiché, le numéro de version). C'est comme la plaque à l'entrée du restaurant : purement informatif, mais agréable.

À partir de maintenant, `app` est **l'application**. Tout ce qu'on veut ajouter (des routes, des règles de sécurité) viendra se greffer sur cet objet `app`.

#### CORS : pourquoi le navigateur bloque, et ce que CORS débloque

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)
```

Voici une notion souvent mal comprise. Notre frontend tourne sur une **adresse** (par exemple `http://localhost:5173`) et notre backend sur une **autre** (`http://localhost:8000`). Pour un navigateur, ce sont **deux origines différentes** (origine = protocole + domaine + port).

Or, par sécurité, **le navigateur interdit par défaut à une page d'appeler une origine différente de la sienne**. C'est une règle de protection qui s'appelle la *Same-Origin Policy* (« politique de même origine »). Sans elle, un site malveillant pourrait, en arrière-plan, appeler votre banque pendant que vous êtes connecté et voler vos données.

> 💡 **Concept**
> *CORS* (« Cross-Origin Resource Sharing », partage de ressources entre origines) est le mécanisme par lequel un serveur dit au navigateur : « Pas de panique, j'autorise **cette origine-là** à m'appeler. »

**Analogie.** Imagine une boîte de nuit avec un videur (le navigateur). Par défaut, le videur ne laisse entrer que les habitués du quartier. CORS, c'est le patron du club (le backend) qui donne au videur une **liste d'invités** : « ces adresses-là sont les bienvenues ». Le frontend est sur la liste, donc il passe.

Détaillons chaque réglage :
- `allow_origins=settings.cors_origins_list` : la **liste blanche** des adresses autorisées (notre frontend). On ne met PAS `*` (« tout le monde ») en production : ce serait laisser la porte grande ouverte.
- `allow_credentials=False` : on n'autorise pas l'envoi automatique de cookies de session. Ici on utilise des **jetons** (vus au module sécurité) envoyés dans un en-tête, pas des cookies, donc on peut le laisser à `False`.
- `allow_methods` : les **verbes HTTP** autorisés (GET pour lire, POST pour créer, etc. ; `OPTIONS` est la demande de vérification que le navigateur envoie **avant** la vraie demande).
- `allow_headers` : les en-têtes que le frontend a le droit d'envoyer, notamment `Authorization` (pour le jeton) et `Content-Type` (pour dire « j'envoie du JSON »).

> ⚠️ **Piège courant**
> Quand un débutant voit dans la console du navigateur une erreur « CORS policy: No 'Access-Control-Allow-Origin' », il croit que son code est cassé. En réalité, le code marche : c'est juste que **l'origine du frontend n'est pas dans la liste blanche** du backend. La solution est côté serveur (ajouter l'origine), pas côté frontend.

#### Le middleware d'en-têtes de sécurité

Un **middleware** (« logiciel du milieu ») est un morceau de code qui s'exécute **automatiquement pour CHAQUE demande**, avant ou après le traitement principal. C'est un **filtre** posé sur le passage. Toutes les demandes passent par lui, sans exception.

**Analogie.** Le middleware est le **portique de contrôle** à l'entrée et à la sortie d'un magasin. Peu importe ce que tu viens acheter, tu passes par le portique. Ici, notre middleware ajoute des **étiquettes de sécurité** sur chaque réponse qui sort.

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

Lisons la logique :
1. `call_next(request)` veut dire « laisse la demande continuer son chemin normal et donne-moi la réponse ». Le `await` est là parce que c'est asynchrone (on attend poliment sans bloquer).
2. Une fois la réponse obtenue, on lui **ajoute des en-têtes** (`response.headers[...]`) avant de la renvoyer.

Que disent ces en-têtes au navigateur ?
- `X-Content-Type-Options: nosniff` : « ne devine pas le type de fichier, fais-moi confiance ». Empêche un navigateur d'exécuter par erreur un fichier comme du code.
- `X-Frame-Options: DENY` : « interdiction d'afficher mon site dans un cadre (iframe) sur un autre site ». Protège contre le *clickjacking* (un attaquant qui superpose un faux bouton sur votre site).
- `Referrer-Policy: no-referrer` : « n'indique pas d'où vient l'utilisateur quand il clique vers un autre site ». Protège la vie privée.
- `Permissions-Policy: geolocation=(self), microphone=(), camera=()` : « j'autorise la géolocalisation seulement pour mon propre site, et je **refuse** micro et caméra à tout le monde ». On désactive ce dont on n'a pas besoin.

> ✅ **À retenir**
> Un middleware s'applique à **toutes** les demandes. Notre middleware de sécurité colle des étiquettes protectrices sur chaque réponse pour durcir le navigateur de l'utilisateur.

#### Brancher les routeurs et la route /health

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

`include_router` **branche** un routeur sur l'application. Souvenez-vous du restaurant : ici on connecte chaque **poste de cuisine** (authentification, repas, chat, notes, utilisateurs) au standard principal. Chaque routeur vit dans son propre fichier, ce qui garde le projet **rangé**.

La route `/health` (« santé ») est une mini-route toute simple qui renvoie `{"status": "ok"}`. Elle sert à **vérifier que le serveur est vivant**. Les outils d'hébergement l'appellent régulièrement : si elle répond « ok », le serveur va bien ; sinon, ils le redémarrent. C'est le **pouls** de l'application.

### Routeur, route, paramètre de chemin et injection de dépendances

Avant d'ouvrir les fichiers des routeurs, posons quatre mots de vocabulaire essentiels.

**1. Le routeur (`APIRouter`).** Un routeur regroupe des routes qui vont ensemble. On lui donne un `prefix` (un préfixe commun d'adresse) et des `tags` (des étiquettes pour ranger la page /docs).

```python
router = APIRouter(prefix="/auth", tags=["Authentification"])
```

Avec `prefix="/auth"`, **toutes** les routes de ce fichier commenceront par `/auth`. Pas besoin de répéter `/auth` partout.

**2. La route (les décorateurs).** Une route associe une **adresse + un verbe** à une **fonction** Python. On l'écrit avec un **décorateur** (la ligne qui commence par `@`) :
- `@router.get(...)` → lire des données
- `@router.post(...)` → créer
- `@router.put(...)` → modifier
- `@router.delete(...)` → supprimer

> 💡 **Concept**
> Un *décorateur* est une étiquette posée juste au-dessus d'une fonction qui lui donne un pouvoir supplémentaire. `@router.get("/me")` veut dire : « quand quelqu'un fait une demande GET sur /me, appelle cette fonction ».

**3. Le paramètre de chemin (`{meal_id}`).** Parfois l'adresse contient une **partie variable**, écrite entre accolades : `/meals/{meal_id}`. Cela veut dire « le numéro du repas se trouve ici, dans l'URL ». Si quelqu'un demande `/meals/42`, alors `meal_id` vaudra `42`. C'est comme un casier numéroté : `/casiers/{numero}`.

**4. L'injection de dépendances (`Depends`).** Voici la pièce maîtresse de FastAPI. Beaucoup de routes ont besoin des **mêmes choses** : une connexion à la base de données, ou l'utilisateur connecté. Plutôt que de répéter ce code dans chaque route, on **demande** ces choses, et FastAPI les **fournit automatiquement**.

```python
def register(payload: UserCreate, db: Session = Depends(get_db)):
```

Ici, `db: Session = Depends(get_db)` veut dire : « FastAPI, avant d'appeler ma fonction, exécute `get_db` et donne-moi le résultat dans la variable `db` ». La fonction n'a pas à savoir **comment** la base est ouverte ou fermée : elle la reçoit toute prête.

> 💡 **Concept**
> L'*injection de dépendances* signifie : « je déclare ce dont j'ai besoin, et le framework me le livre ». Au lieu d'aller chercher mes outils moi-même, on me les **apporte sur un plateau**.

**Analogie.** En cuisine, le commis (FastAPI) prépare votre poste avant que vous arriviez : couteau affûté, planche propre, ingrédients sortis (`db`, `current_user`). Vous dites juste de quoi vous avez besoin, et c'est posé devant vous.

> ✅ **À retenir**
> Routeur = groupe de routes. Route = adresse + verbe → fonction. `{...}` = morceau variable de l'URL. `Depends(...)` = « livre-moi automatiquement cet outil ».

### Le routeur auth : s'inscrire, se connecter, se reconnaître

```python
router = APIRouter(prefix="/auth", tags=["Authentification"])
```

#### register : créer un compte

```python
@router.post("/register", response_model=UserRead, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Un compte existe déjà avec cet email")
    user = User(nom=payload.nom, email=payload.email,
                hashed_password=hash_password(payload.password),
                contraintes_alimentaires=payload.contraintes_alimentaires,
                latitude=payload.latitude, longitude=payload.longitude)
    db.add(user); db.commit(); db.refresh(user)
    return user
```

Décortiquons.
- `@router.post("/register", ...)` : adresse finale `/auth/register`, verbe POST (on **crée** quelque chose).
- `status_code=201` : le code de réponse « 201 Created » (créé avec succès). Par défaut POST renverrait 200 ; ici on précise 201, plus juste.
- `payload: UserCreate` : les données envoyées par le frontend (nom, email, mot de passe…). FastAPI les **vérifie automatiquement** grâce au modèle `UserCreate` (vu dans le module Pydantic).
- **Vérification de doublon** : `db.query(User).filter(User.email == ...).first()` cherche un utilisateur ayant déjà cet email. Si on en trouve un, on lève `HTTPException(400, ...)` : la demande est refusée avec un message clair.
- **Création** : on construit un objet `User`. Notez que le mot de passe n'est **jamais** stocké tel quel : on le passe dans `hash_password(...)` qui le transforme en empreinte illisible.

Les trois lignes magiques de la base de données :
- `db.add(user)` : « prépare cet utilisateur pour l'enregistrer » (il est dans le panier, pas encore payé).
- `db.commit()` : « valide, écris vraiment dans la base » (on passe en caisse).
- `db.refresh(user)` : « relis depuis la base pour récupérer les champs calculés » (l'identifiant `id`, la date de création, attribués par PostgreSQL).

**Analogie.** `add` = mettre l'article dans le caddie. `commit` = payer à la caisse. `refresh` = relire le ticket pour avoir le numéro de transaction généré.

> 💡 **Concept**
> `response_model=UserRead` impose la **forme de la réponse**. Même si l'objet `user` contient `hashed_password`, le modèle `UserRead` ne contient PAS ce champ, donc le mot de passe haché n'est **jamais** renvoyé au frontend.

> ⚠️ **Piège courant**
> Oublier `db.commit()` est un classique : tout semble marcher (pas d'erreur), mais rien n'est sauvegardé. C'est comme remplir son caddie puis sortir du magasin sans passer en caisse : on rentre les mains vides.

#### login : se connecter

```python
@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")
    return Token(access_token=create_access_token(subject=str(user.id)))
```

On cherche l'utilisateur par email, puis on vérifie le mot de passe avec `verify_password`. Si l'utilisateur n'existe pas **OU** si le mot de passe est faux, on renvoie une erreur **401** (« non autorisé »).

Détail de sécurité crucial : **le message d'erreur est identique** dans les deux cas (« Email ou mot de passe incorrect »). Pourquoi ne pas dire « cet email n'existe pas » d'un côté et « mauvais mot de passe » de l'autre ? Parce que cela **renseignerait un attaquant** : il pourrait deviner quels emails sont inscrits chez nous. On reste volontairement vague.

> ⚠️ **Piège courant**
> Donner des messages d'erreur trop précis à la connexion (« email inconnu » vs « mauvais mot de passe ») est une faille classique. Un attaquant s'en sert pour dresser la liste de vos utilisateurs. Toujours **un seul message** flou.

Si tout va bien, on renvoie un `Token` contenant un **jeton d'accès** fabriqué par `create_access_token`. Le frontend gardera ce jeton et le présentera à chaque demande suivante.

#### /me : qui suis-je ?

```python
@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user
```

Cette route renvoie les informations de **l'utilisateur connecté**. Le secret est dans `Depends(get_current_user)` : cette dépendance lit le jeton envoyé, le vérifie, retrouve l'utilisateur, et le pose dans `current_user`. **Si le jeton est absent ou invalide, `get_current_user` bloque la demande** avant même d'entrer dans la fonction. C'est ce qu'on appelle une **route protégée**.

> ✅ **À retenir**
> Pour protéger une route, il suffit d'ajouter `current_user=Depends(get_current_user)` dans ses paramètres. Pas de jeton valide = pas d'entrée.

### Le routeur meals : le plus riche (CRUD + inscriptions + coûts)

```python
router = APIRouter(prefix="/meals", tags=["Repas"])
```

C'est le cœur métier de l'application. On y trouve le **CRUD** (Create, Read, Update, Delete : créer, lire, modifier, supprimer), plus les inscriptions aux repas et le calcul de la répartition des coûts.

#### Deux fonctions « helpers » (aides) réutilisables

Un **helper** est une petite fonction privée (son nom commence par `_`) qui rend service à plusieurs routes pour **éviter de répéter du code**.

```python
def _get_meal_or_404(meal_id, db):
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(404, "Repas introuvable")
    return meal
```

Ce helper va chercher un repas par son identifiant. **S'il n'existe pas**, il lève une erreur **404** (« Not Found », introuvable). Au lieu d'écrire ce contrôle dans chaque route qui manipule un repas, on l'écrit **une seule fois** et on l'appelle partout.

```python
def _build_detail(meal):
    nombre_inscrits = len(meal.inscriptions)
    places_restantes = meal.nombre_max_convives - nombre_inscrits
    prix = float(meal.prix_par_personne)
    cout_total = round(prix * nombre_inscrits, 2)
    repartition = Repartition(prix_par_personne=prix, nombre_inscrits=nombre_inscrits,
        places_restantes=places_restantes, cout_total=cout_total, contribution_par_convive=prix)
    return MealDetail(**MealRead.model_validate(meal).model_dump(),
        cuisinier=ConviveRead.model_validate(meal.cuisinier),
        nombre_inscrits=nombre_inscrits, places_restantes=places_restantes,
        complet=places_restantes <= 0, repartition=repartition,
        convives=[ConviveRead.model_validate(i.convive) for i in meal.inscriptions])
```

Ce helper assemble la **fiche détaillée** d'un repas. Il calcule :
- `nombre_inscrits` : combien de personnes sont inscrites (la longueur de la liste `meal.inscriptions`).
- `places_restantes` : la place maximale moins les inscrits.
- `cout_total` : le prix par personne × le nombre d'inscrits, arrondi à 2 décimales.
- `complet` : vrai si `places_restantes <= 0`.

Puis il fabrique l'objet de réponse `MealDetail`, en y glissant le cuisinier, la liste des convives, et la **répartition** (qui paie quoi). Nous reviendrons sur la répartition.

#### Créer un repas

```python
@router.post("", response_model=MealRead, status_code=201)
def create_meal(payload: MealCreate, db=Depends(get_db), current_user=Depends(get_current_user)):
    meal = Meal(**payload.model_dump(), cuisinier_id=current_user.id)
    db.add(meal); db.commit(); db.refresh(meal)
    return meal
```

L'adresse est `@router.post("")` : avec le préfixe `/meals`, cela donne `/meals`. On crée un `Meal` à partir des données reçues, et **on force** `cuisinier_id=current_user.id`. Pourquoi forcer ? Parce que le cuisinier d'un repas, c'est **forcément la personne connectée qui le crée**. On ne laisse pas le frontend décider de qui est le cuisinier : ce serait une faille (on pourrait créer un repas au nom d'un autre).

#### Lister les repas

```python
@router.get("", response_model=List[MealListItem])
def list_meals(db=Depends(get_db), current_user=Depends(get_current_user)):
    meals = db.query(Meal).order_by(Meal.date_heure).all()
    inscrit_ids = {r.repas_id for r in db.query(Registration).filter(Registration.convive_id == current_user.id).all()}
    # ... construit MealListItem avec est_cuisinier, est_inscrit, complet
```

On récupère tous les repas, **triés par date** (`order_by(Meal.date_heure)`). On construit ensuite l'ensemble `inscrit_ids` : les identifiants des repas où l'utilisateur connecté est **déjà inscrit**. Grâce à cet ensemble, pour chaque repas affiché on peut indiquer `est_cuisinier`, `est_inscrit` et `complet` — pratique pour que le frontend affiche le bon bouton (« S'inscrire » ou « Se désinscrire »).

> 💡 **Concept**
> Un *ensemble* (`{...}` en Python) permet de tester « est-ce que tel identifiant est dedans ? » de façon très rapide. C'est l'équivalent d'une liste d'invités où l'on vérifie un nom d'un coup d'œil.

#### Lire un repas en détail

```python
@router.get("/{meal_id}", response_model=MealDetail)
def get_meal(meal_id, db=..., current_user=...):
    return _build_detail(_get_meal_or_404(meal_id, db))
```

Tout le travail est délégué aux helpers : on récupère le repas (ou 404), puis on construit sa fiche détaillée. Remarquez `{meal_id}` dans l'adresse : c'est le **paramètre de chemin**.

#### Modifier un repas

```python
@router.put("/{meal_id}", response_model=MealRead)
def update_meal(meal_id, payload: MealUpdate, db=..., current_user=...):
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id != current_user.id:
        raise HTTPException(403, "...vos propres repas")
    data = payload.model_dump(exclude_unset=True)
    if "nombre_max_convives" in data and data["nombre_max_convives"] < len(meal.inscriptions):
        raise HTTPException(400, "...inférieur au nombre d'inscrits actuels")
    for champ, valeur in data.items():
        setattr(meal, champ, valeur)
    db.commit(); db.refresh(meal)
    return meal
```

Deux **contrôles métier** importants :
1. **Le propriétaire seulement** : si `meal.cuisinier_id != current_user.id`, on lève **403** (« Forbidden », interdit). On peut être connecté (donc pas 401) mais ne pas avoir le **droit** de modifier ce repas précis (donc 403). Différence subtile mais essentielle : 401 = « je ne sais pas qui tu es », 403 = « je sais qui tu es, mais tu n'as pas le droit ».
2. **Cohérence des places** : on ne peut pas réduire le nombre maximal de convives en dessous du nombre **déjà inscrit**. Sinon on aurait plus d'inscrits que de places, ce qui n'a aucun sens. → erreur **400**.

`exclude_unset=True` est subtil : il ne garde que les champs que le frontend a **réellement envoyés**. Ainsi, modifier seulement le titre ne va pas écraser tous les autres champs avec des valeurs vides. La boucle `setattr(meal, champ, valeur)` applique chaque modification au repas.

> ⚠️ **Piège courant**
> Sans `exclude_unset=True`, une modification partielle effacerait par mégarde les champs non renseignés (ils repasseraient à leur valeur par défaut). C'est une cause fréquente de « mes données ont disparu ! ».

#### Supprimer un repas

```python
@router.delete("/{meal_id}", status_code=204)
def delete_meal(meal_id, db=..., current_user=...):
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id != current_user.id:
        raise HTTPException(403, "...")
    db.delete(meal); db.commit()  # cascade supprime inscriptions/messages/notes
```

`status_code=204` (« No Content ») : on supprime, donc il n'y a rien à renvoyer. Encore le contrôle du propriétaire (403). Le commentaire `# cascade` est important : supprimer un repas supprime **automatiquement** ses inscriptions, messages et notes associés, grâce aux règles « cascade » définies dans les modèles. On ne laisse pas d'orphelins traîner dans la base.

#### Les inscriptions : la gestion des cas limites

C'est ici qu'un débutant apprend la **vraie** valeur d'un backend : penser à **tout ce qui peut mal tourner**.

```python
@router.post("/{meal_id}/register", response_model=RegistrationRead, status_code=201)
def register_to_meal(meal_id, db=..., current_user=...):
    meal = _get_meal_or_404(meal_id, db)
    if meal.cuisinier_id == current_user.id:
        raise HTTPException(400, "...son propre repas")
    if déjà_inscrit:
        raise HTTPException(409, "déjà inscrit")
    if len(meal.inscriptions) >= meal.nombre_max_convives:
        raise HTTPException(409, "complet")
    inscription = Registration(convive_id=current_user.id, repas_id=meal_id, statut="confirmee")
    db.add(inscription); db.commit(); db.refresh(inscription)
    return inscription
```

Regardez l'ordre des vérifications, c'est une **cascade de garde-fous** :
1. **Repas inexistant** → 404 (via le helper).
2. **Le cuisinier veut s'inscrire chez lui** → 400. On ne s'invite pas à son propre repas, on le cuisine !
3. **Déjà inscrit** → **409 (« Conflict », conflit)**. Le 409 dit « ta demande entre en conflit avec l'état actuel : tu y es déjà ».
4. **Repas complet** → 409. Plus de place.

Seulement **après** ces quatre contrôles, on crée l'inscription avec le statut `"confirmee"`.

> 💡 **Concept**
> Le code *409 Conflict* signifie : « ta demande est valable en soi, mais elle se heurte à l'état actuel des choses » (déjà inscrit, ou complet). On le distingue du 400 (demande mal formée) et du 403 (pas le droit).

```python
@router.delete("/{meal_id}/register", status_code=204)   # se désinscrire, 404 si pas inscrit
@router.get("/{meal_id}/registrations", response_model=List[RegistrationRead])   # liste des convives
```

Deux routes complémentaires : se **désinscrire** (204, ou 404 si on n'était pas inscrit), et **lister les convives** d'un repas.

> ✅ **À retenir**
> Un bon backend ne fait pas que « le chemin heureux ». Il anticipe chaque cas limite et renvoie le **bon code** : 400 (demande invalide), 401 (non connecté), 403 (interdit), 404 (introuvable), 409 (conflit).

#### Le calcul de la répartition des coûts

CuisineEnsemble est une plateforme de **partage**, pas de commerce. Le calcul est volontairement simple et **transparent** :
- **Chaque convive paie le prix par personne** (`contribution_par_convive = prix`).
- **Coût total** = prix par personne × nombre d'inscrits.

C'est exactement ce que fait `_build_detail` :
```python
cout_total = round(prix * nombre_inscrits, 2)
```

> ⚠️ **Piège courant**
> CuisineEnsemble ne gère **aucun paiement réel** : pas de carte bancaire, pas de virement. La répartition est purement **informative** (« voici combien chacun devrait participer »). Les convives s'arrangent entre eux. Confondre « afficher un montant » et « encaisser de l'argent » serait une grave erreur de conception.

### Le routeur ratings : six règles métier en cascade

Noter une personne après un repas semble simple, mais c'est plein de règles. Avant d'enregistrer une note, le backend vérifie **six conditions** :

1. **Le repas doit être passé** (on ne note pas un repas qui n'a pas encore eu lieu). → 400
2. **Le noteur doit avoir participé** au repas. → 403
3. **On ne peut pas se noter soi-même.** → 400
4. **La personne notée doit aussi avoir participé** au même repas. → 400/403
5. **Sens autorisé uniquement cuisinier ⇄ convive** : un cuisinier note ses convives, un convive note le cuisinier. Pas de convive notant un autre convive. → 403
6. **Pas de doublon** : on ne note pas deux fois la même personne pour le même repas. → 409

Cette cascade garantit que les notes sont **justes et fiables**. Une réputation qui peut être manipulée ne vaut rien.

#### La fonction is_participant

Plusieurs de ces règles reposent sur une question : « cette personne a-t-elle participé à ce repas ? ». D'où ce helper, dans `participants.py` :

```python
def is_participant(db, meal, user_id):
    if meal.cuisinier_id == user_id:
        return True
    inscription = db.query(Registration).filter(
        Registration.repas_id == meal.id,
        Registration.convive_id == user_id,
    ).first()
    return inscription is not None
```

La logique est limpide :
- Si la personne est **le cuisinier** du repas → elle participe (`return True`).
- Sinon, on cherche une **inscription** liant cette personne à ce repas. Si on en trouve une, elle participe ; sinon, non.

`is not None` renvoie `True` quand une inscription a été trouvée, `False` sinon. Ce petit helper est réutilisé pour les règles 2 et 4 (le noteur **et** le noté doivent être participants).

> ✅ **À retenir**
> Extraire une question récurrente (« est-ce un participant ? ») dans un helper rend les règles métier **lisibles** et évite de copier-coller la même requête partout.

### Le routeur users : la réputation calculée par PostgreSQL

```python
def _compute_reputation(db, user):
    moyenne, nombre = db.query(func.avg(Rating.valeur), func.count(Rating.id)).filter(Rating.note_id == user.id).one()
    return {"user_id": user.id, "nom": user.nom,
            "note_moyenne": round(float(moyenne), 2) if moyenne is not None else None,
            "nombre_avis": nombre}
```

Ici on découvre une chose puissante : **faire calculer la base de données**. `func.avg` (moyenne) et `func.count` (compte) sont des **fonctions SQL** exécutées **par PostgreSQL lui-même**, pas par Python.

Pourquoi ? Imaginez un utilisateur avec 10 000 notes. Si on ramenait les 10 000 notes en Python pour calculer la moyenne nous-mêmes, ce serait lent et lourd. À la place, on demande à PostgreSQL : « calcule directement la moyenne et le compte, et renvoie-moi juste **deux chiffres** ». La base est **conçue** pour ça : c'est ultra-rapide.

**Analogie.** Plutôt que de rapporter tous les bulletins de notes chez vous pour faire la moyenne à la main, vous demandez à l'école (qui a déjà tout) de vous donner directement la moyenne. Un seul chiffre vous revient.

Le `.one()` dit « je m'attends à **une seule ligne** de résultat » (la paire moyenne+compte). Attention au cas où l'utilisateur n'a **aucune note** : `moyenne` vaut alors `None`. C'est pourquoi on écrit `round(float(moyenne), 2) if moyenne is not None else None` : on n'essaie pas d'arrondir « rien ».

```python
@router.get("/{user_id}/reputation", response_model=Reputation)
@router.get("/{user_id}", response_model=UserProfile)   # réputation + avis_reçus
```

Deux routes : une qui renvoie juste la **réputation** (note moyenne + nombre d'avis), et une qui renvoie le **profil complet** (réputation + la liste des avis reçus).

> ⚠️ **Piège courant**
> Oublier le cas `moyenne is None` provoque une erreur dès qu'on consulte un utilisateur **sans aucune note**. Toujours prévoir le « zéro donnée ».

> ✅ **À retenir**
> Pour des calculs sur de grandes quantités (moyenne, comptage), laissez la **base de données** travailler avec `func.avg`, `func.count`, etc. C'est plus rapide et plus propre que de tout ramener en Python.

### ✅ Ce qu'il faut retenir

- **FastAPI** est le cerveau qui décide quoi faire des demandes ; **Uvicorn** est le serveur ASGI qui écoute le réseau et fait entrer les demandes. La page **/docs** (Swagger) liste et teste l'API automatiquement.
- Le fichier **main.py** crée l'`app`, configure **CORS** (la liste blanche d'origines autorisées, car le navigateur bloque par défaut les appels entre origines différentes), pose un **middleware** d'en-têtes de sécurité appliqué à chaque réponse, puis branche les routeurs avec `include_router` et expose `/health`.
- Un **routeur** (`APIRouter`) regroupe des routes sous un `prefix` commun. Une **route** associe une adresse + un verbe (`get/post/put/delete`) à une fonction. `{meal_id}` est un **paramètre de chemin**. `Depends(...)` **injecte** automatiquement des dépendances (`db`, `current_user`).
- **auth** : `register` crée un compte (avec `add/commit/refresh`), `response_model=UserRead` **masque le mot de passe haché**, `login` renvoie un message d'erreur **identique** dans tous les cas pour la sécurité, et `/me` est **protégée** par `Depends(get_current_user)`.
- **meals** : CRUD complet, avec contrôle du **propriétaire** (403), gestion des **cas limites** des inscriptions (404, 400, 409 déjà inscrit, 409 complet), et **répartition** des coûts purement informative (**aucun paiement réel**).
- **ratings** : six règles métier en cascade garantissent des notes justes ; `is_participant` répond à « cette personne a-t-elle participé ? ».
- **users** : la **réputation** est calculée par PostgreSQL via `func.avg` et `func.count`, avec gestion du cas « aucune note » (`None`).
- Les **codes HTTP** racontent une histoire : 201 (créé), 204 (rien à renvoyer), 400 (demande invalide), 401 (non connecté), 403 (interdit), 404 (introuvable), 409 (conflit).

### 📝 Exercices de révision

> 📝 **Exercice 1**
> Expliquez avec vos propres mots la différence entre **FastAPI** et **Uvicorn**, puis dites à quoi sert la page **/docs**.

> 📝 **Exercice 2**
> Le navigateur affiche une erreur CORS quand le frontend appelle le backend. Où faut-il corriger le problème (frontend ou backend) et **pourquoi** ? Que fait concrètement `allow_origins` ?

> 📝 **Exercice 3**
> Dans `register`, à quoi servent respectivement `db.add(user)`, `db.commit()` et `db.refresh(user)` ? Que se passe-t-il si on oublie le `commit` ?

> 📝 **Exercice 4**
> Pourquoi le message d'erreur de `login` est-il **volontairement identique** quand l'email n'existe pas et quand le mot de passe est faux ? Quel risque évite-t-on ?

> 📝 **Exercice 5**
> Donnez le **code HTTP** attendu pour chacun de ces cas lors d'une inscription à un repas : (a) le repas n'existe pas, (b) le cuisinier essaie de s'inscrire à son propre repas, (c) la personne est déjà inscrite, (d) le repas est complet.

> 📝 **Exercice 6**
> Dans `update_meal`, expliquez la différence entre une erreur **403** et une erreur **400**. Donnez un exemple de chacune tiré de cette fonction. À quoi sert `exclude_unset=True` ?

> 📝 **Exercice 7**
> Pourquoi calcule-t-on la réputation avec `func.avg` et `func.count` (côté PostgreSQL) plutôt qu'en ramenant toutes les notes en Python ? Quel cas particulier faut-il gérer et comment le code le fait-il ?

> 📝 **Exercice 8**
> Citez les **six règles** vérifiées par le routeur `ratings` avant d'enregistrer une note, et expliquez en une phrase pourquoi la règle « pas de doublon » protège la fiabilité des réputations.
