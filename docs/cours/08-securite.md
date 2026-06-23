## Module 8 — La sécurité : mots de passe et authentification par jeton

La sécurité, c'est le moment où l'on protège les utilisateurs de **CuisineEnsemble**. Quand Awa s'inscrit avec son mot de passe et son email, notre application devient responsable de ces informations. Ce module explique, sans rien supposer de connu, comment on protège un mot de passe et comment on reconnaît un utilisateur déjà connecté. On va prendre le temps : la sécurité mal comprise est la sécurité mal faite.

### Pourquoi on ne stocke JAMAIS un mot de passe en clair

Imaginons que notre base de données range les mots de passe tels quels, en texte lisible : `awa` → `"soleil123"`. Cela s'appelle stocker « en clair ». C'est une faute grave.

Pourquoi ? Parce qu'une base de données peut être **volée**. Un pirate qui réussit à la copier obtiendrait alors la liste complète des mots de passe de tous les utilisateurs. Pire : comme les gens réutilisent souvent le même mot de passe partout, le pirate pourrait aussi entrer dans leur boîte mail, leur banque, etc. Même nous, les développeurs, ne devons **pas pouvoir lire** les mots de passe de nos utilisateurs.

> 💡 **Concept**
> Un mot de passe en clair, c'est comme écrire le code de ta carte bancaire en gros sur le frigo. Tant que personne n'entre chez toi, ça va. Mais le jour où quelqu'un entre, tout est perdu d'un coup. On veut un système où, même si on entre, le code reste illisible.

La solution : ne jamais ranger le mot de passe lui-même, mais une **empreinte** de ce mot de passe. C'est le rôle du hachage.

### Le hachage : une transformation irréversible

Le **hachage** (*hashing*) transforme un texte en une suite de caractères de taille fixe, appelée **empreinte** (*hash*). Par exemple, `"soleil123"` pourrait devenir `"$2b$12$Kx9...e7Q"`. Trois propriétés sont essentielles :

- **Déterministe pour la vérification** : à partir du même mot de passe, on peut toujours recontrôler qu'il correspond à une empreinte donnée.
- **Irréversible** : à partir de l'empreinte, on ne peut **pas** retrouver le mot de passe d'origine. Il n'existe pas de bouton « décoder ».
- **Sensible** : changer une seule lettre du mot de passe produit une empreinte complètement différente.

> 💡 **Concept**
> Le hachage, c'est comme **mixer un fruit**. À partir d'une pomme, tu obtiens de la compote. Mais à partir de la compote, impossible de reconstruire la pomme entière. On peut juste vérifier : « si je mixe CETTE pomme, est-ce que j'obtiens la même compote ? »

C'est exactement ce qu'on veut pour un mot de passe : on garde la « compote » (l'empreinte) en base. Quand l'utilisateur se reconnecte, on mixe le mot de passe qu'il tape et on compare les deux compotes. On n'a jamais besoin de connaître le mot de passe original.

### Le « sel » (salt) : un grain de hasard

Deux personnes peuvent choisir le même mot de passe, par exemple `"123456"`. Si le hachage était toujours identique, leurs deux empreintes seraient identiques en base. Un pirate verrait alors « tiens, ces 50 comptes ont la même empreinte, c'est sûrement un mot de passe très courant », et il pourrait préparer à l'avance d'immenses tables d'empreintes connues.

Pour empêcher ça, on ajoute au mot de passe un **sel** (*salt*) : une petite valeur **aléatoire et unique** générée pour chaque mot de passe. On hache alors « mot de passe + sel ». Résultat : même avec le même mot de passe, deux utilisateurs obtiennent deux empreintes différentes.

> 💡 **Concept**
> Le sel, c'est comme une **épice secrète différente dans chaque plat**. Deux cuisiniers font le même couscous, mais chacun y met une pincée d'épice unique : impossible de deviner la recette en comparant les deux plats.

Bonne nouvelle pour nous : avec bcrypt, le sel est généré automatiquement et il est **rangé à l'intérieur même de l'empreinte**. On n'a pas à le gérer séparément.

### Pourquoi bcrypt est volontairement lent

`bcrypt` est l'algorithme de hachage que nous utilisons. Sa particularité surprenante : il est **lent exprès**. Là où un calcul normal prend une microseconde, bcrypt prend volontairement une fraction de seconde perceptible.

Pourquoi vouloir de la lenteur ? À cause des attaques par **force brute** : un pirate qui a volé les empreintes essaie des millions de mots de passe à la chaîne pour trouver lesquels donnent la bonne empreinte. Si chaque essai prend une microseconde, il teste des milliards de combinaisons par seconde. Mais si chaque essai prend 0,3 seconde à cause de bcrypt, tester un milliard de combinaisons prendrait des années. La lenteur, ici, est notre alliée.

> ✅ **À retenir**
> Pour un utilisateur honnête qui se connecte une fois, 0,3 seconde ne se remarque même pas. Pour un pirate qui doit faire des milliards d'essais, cette même lenteur rend l'attaque irréaliste. C'est tout l'art de bcrypt.

### Hachage vs chiffrement : ne pas confondre

On confond souvent ces deux mots.

- Le **chiffrement** (*encryption*) est **réversible** : on transforme un message avec une clé, et avec la bonne clé on peut le **déchiffrer** pour retrouver l'original. C'est pour les données qu'on devra relire (un message privé, un fichier secret).
- Le **hachage** est **irréversible** : on ne pourra jamais retrouver l'original. C'est exactement ce qu'on veut pour un mot de passe, qu'on n'a justement **pas besoin** de relire.

> ⚠️ **Piège courant**
> Ne dis jamais « on chiffre le mot de passe ». On le **hache**. Si quelqu'un te dit qu'il peut récupérer les mots de passe en clair de ses utilisateurs, c'est qu'ils sont mal protégés.

### Le code des mots de passe (`security.py`)

Voici les deux fonctions de notre projet. Elles sont courtes mais elles font tout le travail.

```python
def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")
```

Décortiquons :

- `def hash_password(password: str) -> str:` : la fonction reçoit un mot de passe (texte) et renverra un texte (l'empreinte).
- `password.encode("utf-8")` : bcrypt travaille sur des **octets** (des données brutes), pas sur du texte. `.encode("utf-8")` convertit le texte en octets.
- `bcrypt.gensalt()` : génère un **sel aléatoire** tout neuf. C'est lui qui garantit qu'aucune empreinte ne se répète.
- `bcrypt.hashpw(...)` : calcule l'empreinte à partir du mot de passe et du sel.
- `hashed.decode("utf-8")` : reconvertit le résultat (des octets) en texte, pour pouvoir le ranger en base.

```python
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
```

- `plain_password` : le mot de passe que l'utilisateur vient de taper (en clair).
- `hashed_password` : l'empreinte rangée en base lors de l'inscription.
- `bcrypt.checkpw(...)` : bcrypt retrouve le sel **à l'intérieur** de l'empreinte stockée, re-hache le mot de passe tapé avec ce même sel, et compare. Il renvoie `True` si ça correspond, `False` sinon.

> 💡 **Concept**
> `hash_password` sert **une fois**, à l'inscription, pour fabriquer l'empreinte. `verify_password` sert **à chaque connexion**, pour vérifier sans jamais lire le vrai mot de passe.

### De la connexion à la reconnaissance : sessions vs jetons

Une fois l'utilisateur connecté, un nouveau problème apparaît. Le web est **sans mémoire** : chaque requête est indépendante. À chaque clic, le serveur a oublié qui tu es. Comment éviter de redemander le mot de passe à chaque page ? Deux grandes approches existent.

- **Les sessions** : le serveur garde en mémoire une liste « cet utilisateur est connecté ». Il donne au navigateur un petit numéro de ticket. À chaque requête, le serveur cherche ce numéro dans sa mémoire. Inconvénient : le serveur doit **se souvenir** de tout le monde (il a un « état »).
- **Les jetons (*stateless*)** : le serveur ne se souvient de rien. Il donne à l'utilisateur un **jeton** signé qui contient lui-même l'information « je suis l'utilisateur n°7 ». À chaque requête, l'utilisateur présente ce jeton, et le serveur vérifie juste qu'il est authentique. C'est l'approche de notre projet.

> 💡 **Concept**
> La session, c'est le **videur de boîte de nuit** qui retient ton visage. Le jeton, c'est le **bracelet d'entrée** qu'on te met au poignet : le videur n'a rien à retenir, il regarde juste si le bracelet est vrai. Plus simple à gérer quand il y a beaucoup de monde.

### Qu'est-ce qu'un JWT (JSON Web Token)

Le jeton qu'on utilise est un **JWT** (*JSON Web Token*). C'est un texte composé de **trois parties séparées par des points** :

```
header.payload.signature
```

- **header** (en-tête) : décrit le type de jeton et l'algorithme de signature utilisé.
- **payload** (charge utile) : les informations que l'on veut transporter, par exemple « utilisateur n°7 » et « expire à telle heure ». Attention : ces données sont **lisibles** par tout le monde (juste encodées, pas chiffrées). On n'y met donc **jamais** de secret.
- **signature** : un cachet calculé à partir des deux premières parties **et d'une clé secrète** connue du seul serveur.

C'est la signature qui fait toute la force du système. Si un pirate modifie le payload (par exemple en écrivant « utilisateur n°1, l'administrateur »), la signature ne correspondra plus, et le serveur rejettera le jeton. Seul le serveur, qui détient la clé secrète, peut produire une signature valide.

> ⚠️ **Piège courant**
> Le payload d'un JWT est **lisible** par n'importe qui (on peut le décoder en deux clics). N'y range jamais un mot de passe ou une donnée sensible. La signature protège contre la **modification**, pas contre la **lecture**.

Deux champs reviennent toujours dans le payload :

- `sub` (*subject*) : le « sujet » du jeton, c'est-à-dire **qui** il représente. Chez nous, c'est l'identifiant de l'utilisateur.
- `exp` (*expiration*) : la date et l'heure après lesquelles le jeton n'est plus valable. C'est une sécurité : un jeton volé ne marche pas éternellement.

### Le code des jetons (`security.py`)

```python
def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)
```

- `subject` : l'identité à mettre dans le jeton (l'id de l'utilisateur, sous forme de texte).
- `expire = datetime.now(timezone.utc) + timedelta(minutes=...)` : on calcule l'heure d'expiration. On part de l'heure actuelle (en UTC, le temps de référence mondial) et on ajoute un nombre de minutes défini dans la configuration.
- `payload = {"sub": subject, "exp": expire}` : on construit le contenu du jeton avec nos deux champs.
- `jwt.encode(payload, settings.jwt_secret_key, algorithm=...)` : on encode et on **signe** le tout avec la clé secrète. Le résultat est le fameux texte `header.payload.signature`.

```python
def decode_access_token(token: str) -> dict:
    return jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
```

- `jwt.decode(...)` : vérifie la signature avec la clé secrète **et** contrôle que le jeton n'a pas expiré. Si tout est bon, il renvoie le payload sous forme de dictionnaire. Sinon, il lève une erreur. C'est précisément ce qu'on veut : un jeton trafiqué ou périmé est automatiquement refusé.

> ✅ **À retenir**
> `create_access_token` fabrique le bracelet à la connexion. `decode_access_token` vérifie le bracelet à chaque requête : signature valide + non expiré, sinon refus.

### Comment une route devient PROTÉGÉE (`dependencies.py`)

Maintenant, le lien final : comment exiger un jeton valide pour accéder à une route. Tout passe par une fonction nommée `get_current_user`.

```python
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
```

- `oauth2_scheme` : un petit outil de FastAPI qui sait **extraire le jeton** d'une requête. Il le cherche dans l'en-tête HTTP `Authorization`. Le `tokenUrl="auth/login"` indique simplement où le client peut aller chercher un jeton (la route de connexion), surtout pour la documentation automatique.

```python
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
```

- `token: str = Depends(oauth2_scheme)` : FastAPI utilise `oauth2_scheme` pour récupérer automatiquement le jeton de la requête et le passer ici. Si aucun jeton n'est fourni, l'accès est refusé d'office.
- `db: Session = Depends(get_db)` : on récupère aussi une connexion à la base, car on devra y chercher l'utilisateur.

```python
    credentials_exception = HTTPException(status_code=401, detail="Jeton invalide ou expiré",
                                          headers={"WWW-Authenticate": "Bearer"})
```

- On prépare à l'avance l'erreur à lever en cas de problème : un code **401** (« non autorisé ») avec un message clair. L'en-tête `WWW-Authenticate: Bearer` indique au client le type d'authentification attendu.

```python
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception
```

- `payload = decode_access_token(token)` : on décode et on vérifie le jeton. S'il est trafiqué ou expiré, une erreur est levée.
- `user_id = payload.get("sub")` : on récupère l'identité contenue dans le champ `sub`.
- `if user_id is None: raise credentials_exception` : si le jeton ne contient pas d'identité, on refuse.
- `except jwt.PyJWTError: raise credentials_exception` : toute erreur de décodage (signature fausse, jeton périmé...) est attrapée ici et transformée en un propre refus 401.

```python
    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user
```

- On cherche en base l'utilisateur dont l'id correspond. `int(user_id)` reconvertit le texte du jeton en nombre.
- Si aucun utilisateur n'existe (compte supprimé, par exemple), on refuse.
- Sinon, on **renvoie l'objet utilisateur**. À partir de là, la route saura exactement qui parle.

> 💡 **Concept**
> `get_current_user`, c'est le **videur qui vérifie le bracelet à l'entrée**. Si le bracelet est faux, déchiré ou périmé, tu n'entres pas (401). S'il est bon, le videur sait même ton nom et te laisse passer.

### L'en-tête `Authorization: Bearer <token>` et le code 401

Concrètement, comment le client présente son bracelet ? Il ajoute à sa requête un en-tête HTTP :

```
Authorization: Bearer eyJhbGci...le_jeton_complet...
```

Le mot `Bearer` (« porteur ») signifie « celui qui porte ce jeton ». C'est exactement cet en-tête que `oauth2_scheme` va lire. Et le code **401** est la réponse standard du web pour dire « tu n'es pas authentifié, je ne te connais pas ».

La conséquence pratique est très simple : **toute route qui écrit `Depends(get_current_user)` dans ses paramètres est protégée**. FastAPI exécutera `get_current_user` avant le code de la route ; si le jeton est absent ou invalide, la route n'est jamais atteinte et le client reçoit un 401.

```python
def lire_mon_profil(current_user: User = Depends(get_current_user)):
    return current_user
```

Ici, `current_user` ne peut exister que si le jeton est valide. Aucun visiteur anonyme ne peut entrer.

> ⚠️ **Piège courant**
> Oublier `Depends(get_current_user)` sur une route sensible la laisse **grande ouverte** à tout le monde. La protection n'est pas automatique : c'est à toi de l'ajouter sur chaque route à protéger.

### Une note sur les en-têtes de sécurité et CORS

Deux notions complètent la sécurité, et seront détaillées dans le module FastAPI :

- Les **en-têtes de sécurité** : de petites consignes ajoutées aux réponses du serveur pour mieux protéger le navigateur (par exemple lui demander de ne pas deviner les types de fichiers, ou de forcer les connexions sécurisées).
- Le **CORS** (*Cross-Origin Resource Sharing*) : une règle qui décide **quels sites web** ont le droit d'appeler notre API. Comme notre frontend et notre backend vivent à des adresses différentes, il faut explicitement autoriser le frontend, tout en refusant les sites inconnus.

> ✅ **À retenir**
> Sécuriser, ce n'est pas seulement protéger les mots de passe : c'est aussi contrôler qui peut parler à l'API (CORS) et donner de bonnes consignes au navigateur (en-têtes de sécurité). Chaque couche compte.

### ✅ Ce qu'il faut retenir

- On ne stocke **jamais** un mot de passe en clair : on range une **empreinte** issue du **hachage** (irréversible, comme mixer un fruit).
- Le **sel** ajoute du hasard unique pour que deux mots de passe identiques donnent des empreintes différentes ; bcrypt le gère et le range dans l'empreinte.
- **bcrypt est lent exprès** : invisible pour un utilisateur, mais ruineux pour une attaque par force brute.
- **Hachage ≠ chiffrement** : le hachage est irréversible, le chiffrement est réversible avec une clé.
- L'authentification par **jeton (stateless)** évite au serveur de mémoriser les connexions ; le **JWT** contient `header.payload.signature`, avec les champs `sub` (qui) et `exp` (jusqu'à quand).
- La **clé secrète** sert à signer le jeton : sans elle, impossible de fabriquer un jeton valide ; le payload reste **lisible**, donc sans secret dedans.
- Une route est **protégée** dès qu'elle écrit `Depends(get_current_user)` ; un jeton absent ou invalide donne un code **401**.

### 📝 Exercices de révision

1. Explique avec tes propres mots, à un ami non informaticien, pourquoi on « mixe » les mots de passe au lieu de les ranger tels quels.
2. Pourquoi deux utilisateurs ayant choisi le même mot de passe se retrouvent-ils avec deux empreintes différentes en base ? Quel mot-clé technique entre en jeu ?
3. En quoi la **lenteur** de bcrypt est-elle un avantage et non un défaut ? Donne l'exemple d'un attaquant.
4. Donne deux différences entre **hachage** et **chiffrement**, puis dis laquelle des deux on utilise pour un mot de passe.
5. Décris les trois parties d'un JWT et indique laquelle protège contre la modification. Peut-on y cacher une donnée secrète ? Pourquoi ?
6. Reprends `get_current_user` et explique, ligne par ligne, ce qui se passe lorsqu'un client envoie un jeton expiré.
