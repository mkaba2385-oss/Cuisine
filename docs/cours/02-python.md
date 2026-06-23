## Module 2 — Les bases de Python (pour lire le backend)

Bienvenue dans le monde de Python ! Le « backend » (la partie serveur) de notre projet **CuisineEnsemble** est écrit dans ce langage. Avant de pouvoir lire et comprendre ce code, il faut apprendre l'alphabet et la grammaire de Python. Pas d'inquiétude : on part vraiment de zéro.

### Qu'est-ce qu'un langage de programmation ?

Un ordinateur ne comprend que des suites de 0 et de 1. C'est illisible pour un humain. Un **langage de programmation** est une langue intermédiaire : nous écrivons des instructions presque en anglais, et un programme spécial (l'interpréteur Python) les traduit pour la machine.

> 💡 **Concept**
> Un langage de programmation, c'est comme une **recette de cuisine** : une suite d'instructions claires (« coupe les oignons », « fais chauffer la poêle ») exécutées dans l'ordre. L'ordinateur suit la recette à la lettre, sans jamais improviser.

Pourquoi Python ? Parce qu'il est lisible, proche de l'anglais courant, et très utilisé pour construire des serveurs web (comme le nôtre, avec FastAPI).

### Les variables et les types

Une **variable** est une boîte étiquetée dans laquelle on range une valeur pour la réutiliser plus tard.

```python
prenom = "Awa"
age = 30
```

Ici, `prenom` et `age` sont des étiquettes. Le signe `=` veut dire « range dans la boîte » (ce n'est PAS l'égalité des maths).

> 💡 **Concept**
> Une variable est une **boîte de rangement** avec une étiquette. Tu peux regarder ce qu'il y a dedans (lire) ou changer son contenu (réassigner).

Chaque valeur a un **type**, c'est-à-dire une nature. Les types de base sont :

- `str` (*string* = chaîne de caractères) : du texte, toujours entre guillemets. Ex : `"bonjour"`, `"awa@mail.com"`.
- `int` (*integer* = entier) : un nombre sans virgule. Ex : `42`, `0`, `-7`.
- `float` (nombre à virgule flottante) : un nombre décimal. Ex : `3.14`, `19.99`.
- `bool` (*boolean* = booléen) : vrai ou faux, uniquement `True` ou `False`.
- `None` : l'absence de valeur, le « rien », la boîte vide.

```python
titre = "Couscous royal"   # str
places = 6                 # int
prix = 12.5                # float
complet = False            # bool
adresse = None             # None : pas encore d'adresse
```

> ⚠️ **Piège courant**
> `"6"` (entre guillemets) est un texte, pas un nombre. `6 + 6` donne `12`, mais `"6" + "6"` colle les deux textes et donne `"66"`. Vérifie toujours le type de tes valeurs !

### Les chaînes de caractères et les f-strings

Le texte est partout dans une application. Python permet d'**insérer des variables dans un texte** grâce aux *f-strings* (chaînes formatées). On place un `f` juste avant le guillemet, puis on met les variables entre accolades `{ }`.

```python
prenom = "Awa"
message = f"Bonjour {prenom}, bienvenue !"
# message vaut : "Bonjour Awa, bienvenue !"
```

Dans notre projet, on construit l'adresse de connexion à la base de données avec une f-string :

```python
f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
```

Lis-la calmement : tout le texte fixe (`postgresql+psycopg2://`, les `:`, le `@`, le `/`) reste tel quel, et Python remplace `{user}`, `{password}`, `{host}`, `{port}`, `{db}` par le contenu réel de ces variables. Le résultat ressemble à `postgresql+psycopg2://admin:secret@localhost:5432/cuisine`.

> 💡 **Concept**
> Une f-string, c'est un **texte à trous**. Tu écris la phrase, et Python remplit les trous `{...}` avec la valeur des variables.

### Les listes et les dictionnaires (et le lien avec JSON)

Une **liste** est une suite ordonnée de valeurs, entre crochets `[ ]`.

```python
fruits = ["pomme", "banane", "mangue"]
fruits[0]   # "pomme" (on commence à compter à 0 !)
```

Un **dictionnaire** associe des **clés** à des **valeurs**, entre accolades `{ }`. C'est parfait pour décrire un objet du monde réel.

```python
repas = {
    "titre": "Couscous royal",
    "places": 6,
    "complet": False
}
repas["titre"]   # "Couscous royal"
```

> 💡 **Concept**
> Une liste est comme une **liste de courses numérotée** ; un dictionnaire est comme une **fiche d'identité** où chaque ligne a un libellé (clé) et une réponse (valeur).

Ce format dictionnaire ressemble énormément au **JSON**, le langage que le backend et le frontend utilisent pour s'échanger des données (on le détaille au Module 3). Retenir cette ressemblance t'aidera plus tard.

### Les conditions : if / elif / else

Un programme doit souvent **choisir** quoi faire selon une situation.

```python
places = 0
if places > 0:
    print("Il reste de la place")
elif places == 0:
    print("C'est complet")
else:
    print("Erreur : nombre négatif")
```

- `if` (si) teste une condition. Si elle est vraie, le bloc s'exécute.
- `elif` (sinon si) teste une autre condition.
- `else` (sinon) couvre tous les autres cas.

Remarque le `==` (double égal) : c'est le test d'égalité (« est-ce égal ? »), à ne pas confondre avec le `=` simple (rangement dans une variable).

> ⚠️ **Piège courant**
> `=` range une valeur ; `==` compare deux valeurs. `if x = 5` est une erreur. Il faut `if x == 5`.

### Les boucles for

Une **boucle** répète une action pour chaque élément d'une liste.

```python
fruits = ["pomme", "banane", "mangue"]
for fruit in fruits:
    print(fruit)
```

À chaque tour, la variable `fruit` prend la valeur suivante de la liste, et le bloc s'exécute. Ici, on affiche les trois fruits l'un après l'autre.

> 💡 **Concept**
> Une boucle `for`, c'est comme **distribuer une feuille à chaque élève** de la classe : on fait le même geste, une fois par personne, jusqu'à ce qu'il n'y en ait plus.

### Les fonctions : def, paramètres, valeurs par défaut, return

Une **fonction** est un bloc de code réutilisable, qu'on définit une fois et qu'on peut appeler autant de fois qu'on veut. On la déclare avec `def`.

```python
def saluer(prenom, politesse="Bonjour"):
    return f"{politesse} {prenom} !"

saluer("Awa")                 # "Bonjour Awa !"
saluer("Awa", "Bienvenue")    # "Bienvenue Awa !"
```

- `prenom` et `politesse` sont des **paramètres** (les ingrédients que la fonction reçoit).
- `politesse="Bonjour"` est une **valeur par défaut** : si on ne donne pas cet argument, Python utilise « Bonjour ».
- `return` (retourner) renvoie le résultat à celui qui a appelé la fonction.

> 💡 **Concept**
> Une fonction, c'est une **machine à café** : tu mets des ingrédients (paramètres), elle fait son travail, et elle te rend un résultat (return).

### L'indentation : crucial en Python !

En Python, les **espaces en début de ligne** (l'indentation) ne sont pas décoratifs : ils déterminent **quels blocs vont ensemble**. Les langages utilisent souvent des accolades `{ }` pour ça ; Python, lui, utilise l'alignement.

```python
if places > 0:
    print("Place libre")   # DANS le if (indenté)
print("Fin")               # HORS du if (non indenté)
```

> ⚠️ **Piège courant**
> Une indentation incorrecte casse le programme (`IndentationError`). Utilise toujours **4 espaces** par niveau, et reste cohérent. Ne mélange jamais espaces et tabulations.

### Les imports et les modules

Un programme est découpé en plusieurs fichiers appelés **modules**. Pour utiliser le code d'un autre fichier, on l'**importe**.

```python
from app.config import settings
```

Cette ligne se lit : « depuis le fichier `app/config`, va chercher `settings` et rends-le utilisable ici ». C'est exactement ce que fait notre backend pour récupérer sa configuration.

> 💡 **Concept**
> Importer, c'est comme **emprunter un outil au voisin** au lieu de le racheter : le code est écrit une fois, puis réutilisé partout.

### Les classes et les objets

Une **classe** est un modèle (un moule) qui décrit un type d'objet : ses **attributs** (ses données) et ses **méthodes** (ses actions). Un **objet** est un exemplaire créé à partir de ce moule.

```python
class Utilisateur:
    def __init__(self, email, nom):
        self.email = email   # attribut
        self.nom = nom       # attribut

    def saluer(self):        # méthode
        return f"Bonjour {self.nom}"

u = Utilisateur("awa@mail.com", "Awa")
u.nom            # "Awa"
u.saluer()       # "Bonjour Awa"
```

- `__init__` est le « constructeur » : il s'exécute à la création de l'objet pour remplir ses attributs.
- `self` désigne **l'objet lui-même**. C'est le mot par lequel un objet parle de ses propres données.

> 💡 **Concept**
> Une classe est le **plan d'une maison** ; chaque objet est une **maison réellement construite** à partir de ce plan. `self` veut dire « cette maison-ci ».

Dans notre backend, les tables de la base de données (User, Meal...) sont décrites par des classes de ce genre.

### Les décorateurs

Un **décorateur** est une ligne qui commence par `@`, placée juste au-dessus d'une fonction. Il **emballe** la fonction pour lui ajouter un comportement, sans modifier son intérieur.

```python
@router.post("/login")
def login(...):
    ...
```

Ici, `@router.post("/login")` dit à FastAPI : « cette fonction doit s'exécuter quand quelqu'un envoie une requête POST à l'adresse `/login` ». La fonction reste la même ; le décorateur lui donne un rôle supplémentaire.

> 💡 **Concept**
> Un décorateur, c'est un **emballage cadeau** : le cadeau (la fonction) ne change pas, mais l'emballage ajoute quelque chose autour (ici : « réponds à telle adresse web »).

On rencontre aussi `@property`, qui transforme une méthode en faux attribut qu'on lit sans parenthèses.

### Les exceptions : try / except et raise

Une **exception** est une erreur qui survient pendant l'exécution. On peut l'attraper avec `try` / `except` pour éviter que le programme plante brutalement.

```python
try:
    resultat = 10 / nombre
except ZeroDivisionError:
    print("Division par zéro impossible")
```

On peut aussi **déclencher** volontairement une erreur avec `raise`. Dans une API web, on signale ainsi un problème au client :

```python
raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")
```

`401` est un code standard signifiant « non autorisé ».

> 💡 **Concept**
> `raise`, c'est **tirer la sonnette d'alarme** : « stop, quelque chose ne va pas, voici pourquoi ».

### Un mot sur async / await

Certaines opérations sont **longues** (attendre la base de données, attendre le réseau). La programmation **asynchrone** permet, pendant cette attente, de faire autre chose plutôt que de rester bloqué. Une fonction déclarée `async def` peut utiliser `await` pour dire « attends ce résultat, mais libère la place pendant ce temps ».

> 💡 **Concept**
> `async`/`await`, c'est un **serveur de restaurant** : pendant que la cuisine prépare un plat (attente), il va prendre la commande d'une autre table au lieu de rester planté.

Reste simple pour l'instant : retiens juste que ces mots signalent des opérations qui prennent du temps.

### Lire une vraie route FastAPI

Mettons tout ensemble sur un exemple réel du projet :

```python
@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")
    access_token = create_access_token(subject=str(user.id))
    return Token(access_token=access_token)
```

Décortiquons ligne par ligne :

- `@router.post("/login", response_model=Token)` : décorateur. Cette fonction répond aux requêtes POST sur `/login`, et la réponse aura la forme d'un `Token`.
- `def login(payload: LoginRequest, db: Session = Depends(get_db)):` : la fonction reçoit `payload` (les données envoyées, du type `LoginRequest`) et `db` (la connexion à la base, fournie automatiquement par `Depends`).
- `user = db.query(User).filter(User.email == payload.email).first()` : on cherche dans la base le premier utilisateur dont l'email correspond à celui envoyé.
- `if not user or not verify_password(...)` : si aucun utilisateur n'est trouvé, **ou** si le mot de passe est faux...
- `raise HTTPException(status_code=401, ...)` : ...on déclenche une erreur 401 « non autorisé ».
- `access_token = create_access_token(subject=str(user.id))` : sinon, on crée un jeton de connexion.
- `return Token(access_token=access_token)` : on renvoie ce jeton au client.

> ✅ **À retenir**
> Lire du code, c'est comme lire une recette : repère d'abord la **structure** (décorateur, nom de fonction, conditions, return), puis comprends chaque ligne. Tu sais déjà tout ce qu'il faut pour décoder cette route !

### ✅ Ce qu'il faut retenir

- Une **variable** range une valeur ; chaque valeur a un **type** (`str`, `int`, `float`, `bool`, `None`).
- Les **f-strings** insèrent des variables dans un texte avec `f"... {variable} ..."`.
- Les **listes** (`[ ]`) et **dictionnaires** (`{ }`) regroupent des données ; le dictionnaire ressemble au JSON.
- Les **conditions** (`if/elif/else`) choisissent, les **boucles** (`for`) répètent, les **fonctions** (`def ... return`) réutilisent du code.
- L'**indentation** (4 espaces) définit les blocs : c'est vital en Python.
- Les **classes** décrivent des objets (attributs + méthodes, avec `self`) ; les **décorateurs** (`@...`) emballent une fonction ; les **exceptions** (`try/except`, `raise`) gèrent les erreurs ; `async`/`await` gère les attentes longues.

### 📝 Exercices de révision

1. Crée une variable `meal` qui est un dictionnaire avec les clés `"titre"`, `"places"` et `"complet"`. Affiche une phrase avec une f-string : `"Le repas X propose Y places"`.
2. Écris une fonction `est_disponible(places)` qui renvoie `True` si `places` est supérieur à 0, et `False` sinon. Teste-la avec `0` et `3`.
3. Écris une boucle `for` qui parcourt une liste de trois titres de repas et affiche chacun précédé de « Repas : ».
4. Explique avec tes propres mots la différence entre `=` et `==`, puis entre une liste et un dictionnaire.
5. Reprends la route `login` ci-dessus et explique, en français, ce qui se passe quand le mot de passe envoyé est incorrect.
