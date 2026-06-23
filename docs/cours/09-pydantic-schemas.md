## Module 9 — La validation des données avec Pydantic (les schémas)

Quand un utilisateur envoie des données à notre API **CuisineEnsemble** (créer un repas, s'inscrire, noter un convive), ces données arrivent du monde extérieur. Or, on ne contrôle pas ce que le monde extérieur envoie. Ce module explique comment **vérifier** automatiquement chaque donnée entrante, et comment décrire proprement la forme des données échangées grâce à **Pydantic** et à ses **schémas**.

### Pourquoi valider les données entrantes

Une règle d'or en programmation web : **ne jamais faire confiance au client**. Le « client », c'est le navigateur ou l'application qui appelle notre API. Même si notre propre frontend envoie des données bien formées, n'importe qui peut envoyer une requête « à la main » avec des données absurdes : un prix négatif, un email qui n'en est pas un, un titre vide, un nombre de convives à zéro, voire un champ entièrement manquant.

Si on accepte ces données sans contrôle, on remplit notre base d'incohérences et on ouvre la porte aux bugs et aux attaques.

> 💡 **Concept**
> Valider les données, c'est comme un **contrôle de sécurité à l'aéroport**. On ne laisse pas passer n'importe quel bagage : on vérifie qu'il respecte les règles (taille, contenu) avant l'embarquement. Pareil pour les données : on les inspecte à l'entrée.

### Pydantic et la validation automatique

**Pydantic** est une bibliothèque Python qui valide les données pour nous, automatiquement, à partir d'une simple **description**. On décrit la forme attendue des données dans une classe, et Pydantic se charge de vérifier chaque champ, de signaler les erreurs, et même de convertir les types quand c'est possible.

Le bénéfice : on n'écrit pas des dizaines de `if` à la main pour vérifier chaque champ. On **déclare** les règles une fois, et Pydantic les applique à chaque requête.

> ✅ **À retenir**
> Avec Pydantic, on **décrit** ce qu'on attend, et la vérification se fait toute seule. Moins de code, moins d'oublis, plus de sécurité.

### Modèle vs schéma : ne pas confondre

C'est la distinction la plus importante de ce module.

- Un **modèle** (vu au module SQLAlchemy) décrit une **table de la base de données**. C'est la structure de stockage : colonnes, types SQL, relations. Exemple : la classe `User` qui correspond à la table des utilisateurs, mot de passe haché compris.
- Un **schéma** (Pydantic) décrit un **contrat d'API** : la forme des données qui **entrent** et qui **sortent** par les routes. C'est ce que le client a le droit d'envoyer et ce qu'il recevra en retour.

> 💡 **Concept**
> Le modèle, c'est le **plan de l'entrepôt** (comment les marchandises sont rangées en interne). Le schéma, c'est le **bon de commande et le bon de livraison** (ce que le client demande et ce qu'on lui remet). Les deux peuvent volontairement différer.

Pourquoi les séparer ? Parce qu'on ne veut **pas** exposer tout l'entrepôt au client. Le modèle `User` contient `hashed_password` ; le client ne doit jamais le voir. Le schéma de sortie, lui, ne mentionnera tout simplement pas ce champ.

### Entrée vs sortie : Create / Update vs Read

On distingue trois grandes familles de schémas :

- Les schémas **Create** : ce que le client envoie pour **créer** un objet. Ici, le mot de passe est attendu (à l'inscription).
- Les schémas **Update** : ce que le client envoie pour **modifier** un objet, souvent avec tous les champs optionnels (mise à jour partielle).
- Les schémas **Read** : ce que l'API **renvoie**. Ici, on filtre soigneusement (jamais de mot de passe).

> ⚠️ **Piège courant**
> Utiliser un seul schéma pour l'entrée et la sortie est une erreur fréquente. On finirait par renvoyer des champs sensibles, ou à exiger en entrée des champs que seul le serveur calcule (comme l'`id`). Séparer entrée et sortie, c'est se protéger.

### Les schémas de l'utilisateur

```python
class UserCreate(BaseModel):
    nom: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    contraintes_alimentaires: Optional[List[str]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
```

Lisons-le calmement :

- `class UserCreate(BaseModel):` : on hérite de `BaseModel`, la classe de base de Pydantic qui apporte la validation automatique.
- `nom: str = Field(min_length=1, max_length=100)` : le nom est un texte obligatoire, d'au moins 1 caractère (donc **non vide**) et d'au plus 100. `Field(...)` ajoute ces **contraintes**.
- `email: EmailStr` : `EmailStr` est un type spécial de Pydantic qui vérifie que la valeur est un **email valide** (présence du `@`, d'un domaine...). Si ce n'est pas un email, la requête est rejetée.
- `password: str = Field(min_length=8, max_length=72)` : le mot de passe doit faire entre 8 et 72 caractères.
- `contraintes_alimentaires: Optional[List[str]] = None` : une liste de textes **optionnelle**. `Optional[...]` veut dire « peut être absent », et `= None` fournit la valeur par défaut quand le client ne l'envoie pas.
- `latitude` / `longitude` : des nombres décimaux optionnels (la position de l'utilisateur).

> ⚠️ **Piège courant**
> Le `max_length=72` du mot de passe n'est pas arbitraire : **bcrypt ne prend en compte que les 72 premiers octets** d'un mot de passe. Au-delà, les caractères sont ignorés silencieusement. On limite donc volontairement à 72 pour éviter toute confusion de sécurité.

```python
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str
    email: EmailStr
    contraintes_alimentaires: Optional[List[str]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
```

- C'est le schéma **renvoyé** par l'API. Remarque l'essentiel : il ne contient **aucun mot de passe**. Le client recevra l'id, le nom, l'email et la position, jamais le `hashed_password`.
- `model_config = ConfigDict(from_attributes=True)` : ligne clé. Elle autorise Pydantic à **construire ce schéma directement à partir d'un objet** (par exemple un objet `User` venant de la base). Sans cette option, Pydantic n'accepterait qu'un dictionnaire. Avec elle, on peut écrire `UserRead.model_validate(user_sqlalchemy)` et Pydantic ira lire les attributs de l'objet (`user.id`, `user.nom`...).

> 💡 **Concept**
> `from_attributes=True`, c'est l'**adaptateur** entre le monde de la base (objets SQLAlchemy) et le monde de l'API (schémas Pydantic). Il sait recopier les attributs d'un objet dans le schéma de sortie.

```python
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

- Le schéma renvoyé après une connexion réussie. `access_token` est le jeton JWT (vu au module sécurité). `token_type: str = "bearer"` a une **valeur par défaut** : si on ne précise rien, ce sera `"bearer"`.

### `response_model` : filtrer la sortie

Comment garantir que l'API renvoie bien `UserRead` (sans mot de passe) et pas l'objet complet ? Grâce à `response_model` sur la route :

```python
@router.get("/me", response_model=UserRead)
def lire_profil(current_user: User = Depends(get_current_user)):
    return current_user
```

Même si on renvoie l'objet `current_user` complet (qui contient `hashed_password`), FastAPI le **filtre** à travers `UserRead` avant de l'envoyer. Tout champ absent de `UserRead` est automatiquement retiré de la réponse.

> ✅ **À retenir**
> `response_model` est un **filtre de sortie**. Il garantit que seuls les champs déclarés sortent de l'API, peu importe ce que la route renvoie. C'est notre meilleure protection contre la fuite accidentelle de données sensibles.

### Les schémas du repas

```python
class MealCreate(BaseModel):
    titre: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None
    date_heure: datetime
    latitude: float
    longitude: float
    prix_par_personne: float = Field(ge=0)
    nombre_max_convives: int = Field(ge=1)
    allergenes: Optional[List[str]] = None
    regimes_compatibles: Optional[List[str]] = None
```

- `titre` : texte obligatoire, non vide, max 200 caractères.
- `description: Optional[str] = None` : description facultative.
- `date_heure: datetime` : une date-heure. Pydantic sait convertir un texte au bon format (par ex. `"2026-06-20T19:30:00"`) en véritable objet date.
- `latitude` / `longitude` : ici **obligatoires** (un repas a forcément un lieu).
- `prix_par_personne: float = Field(ge=0)` : `ge` veut dire *greater or equal* (« supérieur ou égal à »). Donc le prix doit être **≥ 0** : pas de prix négatif.
- `nombre_max_convives: int = Field(ge=1)` : au moins 1 convive. Un repas pour zéro personne n'a pas de sens.
- `allergenes` / `regimes_compatibles` : listes de textes optionnelles.

> 💡 **Concept**
> Les contraintes `ge` (≥), `le` (≤), `min_length`, `max_length` sont des **garde-fous**. Elles disent à Pydantic « refuse tout de suite si la valeur sort de ces limites », avant même que ton code ne s'exécute.

```python
class MealUpdate(BaseModel):  # tous champs optionnels = mise à jour partielle
    titre: Optional[str] = Field(default=None, min_length=1, max_length=200)
    ...
```

- Pour une **mise à jour partielle**, tous les champs deviennent optionnels. Le client peut n'envoyer que le `titre`, ou que le prix, sans devoir renvoyer tout le repas.
- `titre: Optional[str] = Field(default=None, min_length=1, max_length=200)` : si le titre est fourni, il doit quand même respecter ses contraintes (non vide, max 200). Mais s'il est absent (`default=None`), on ne le modifie pas. On garde donc la validation **tout en autorisant l'absence**.

### L'héritage de schémas : ne pas se répéter

```python
class MealRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int; titre: str; ...; cuisinier_id: int

class MealListItem(MealRead):  # hérite + enrichit
    nombre_inscrits: int; places_restantes: int; complet: bool
    est_cuisinier: bool; est_inscrit: bool
```

- `MealRead` est le schéma de base d'un repas renvoyé : ses informations brutes (`id`, `titre`, ..., `cuisinier_id`). Comme pour l'utilisateur, `from_attributes=True` permet de le construire depuis un objet de la base.
- `class MealListItem(MealRead):` : ce schéma **hérite** de `MealRead`. Il récupère **tous** ses champs, puis en **ajoute** de nouveaux, calculés : `nombre_inscrits`, `places_restantes`, `complet`, et des indicateurs personnalisés `est_cuisinier` (« suis-je l'organisateur ? ») et `est_inscrit` (« suis-je inscrit à ce repas ? »).

> 💡 **Concept**
> L'héritage de schémas, c'est comme une **recette de base que l'on enrichit**. `MealRead` est la pâte de base ; `MealListItem` reprend cette pâte et ajoute des ingrédients. On ne réécrit pas la pâte à chaque fois.

```python
class Repartition(BaseModel):
    prix_par_personne: float; nombre_inscrits: int; places_restantes: int
    cout_total: float; contribution_par_convive: float

class MealDetail(MealRead):
    cuisinier: ConviveRead; nombre_inscrits: int; places_restantes: int
    complet: bool; repartition: Repartition; convives: List[ConviveRead]
```

- `Repartition` décrit le **partage des frais** : le coût total et la contribution par convive. C'est un schéma à part, réutilisable.
- `MealDetail` hérite aussi de `MealRead` mais va plus loin que `MealListItem` : il **imbrique** d'autres schémas. `cuisinier: ConviveRead` est un schéma dans le schéma, `repartition: Repartition` en est un autre, et `convives: List[ConviveRead]` est une **liste de schémas**. Pydantic valide tout cet emboîtement, à tous les niveaux.

> ✅ **À retenir**
> Les schémas peuvent **s'imbriquer** (un schéma comme champ d'un autre) et former des **listes** (`List[ConviveRead]`). Pydantic valide la structure entière, en profondeur.

### Les schémas de notation et de réputation

```python
class RatingCreate(BaseModel):
    note_id: int
    valeur: int = Field(ge=1, le=5)
    commentaire: Optional[str] = None
```

- `note_id: int` : l'identifiant de l'élément noté.
- `valeur: int = Field(ge=1, le=5)` : la note doit être un entier **entre 1 et 5** inclus (`ge=1` et `le=5`). Impossible d'envoyer un 0 ou un 7. C'est l'exemple parfait d'une double contrainte qui sécurise une note d'étoiles.
- `commentaire: Optional[str] = None` : un commentaire facultatif.

```python
class Reputation(BaseModel):
    user_id: int; nom: str; note_moyenne: Optional[float] = None; nombre_avis: int
```

- Schéma de **sortie** résumant la réputation d'un utilisateur : son id, son nom, sa note moyenne et le nombre d'avis.
- `note_moyenne: Optional[float] = None` : la moyenne est optionnelle, car un utilisateur **sans aucun avis** n'a pas encore de moyenne (`None`). On évite ainsi de mentir avec un faux `0`.

### L'erreur de validation automatique : le code 422

Que se passe-t-il quand le client envoie des données invalides (prix négatif, email sans `@`, note à 7, titre vide) ? Pydantic et FastAPI rejettent la requête **automatiquement**, avant que le code de la route ne s'exécute, et renvoient un code **422** (*Unprocessable Entity*, « contenu non traitable »).

La réponse 422 décrit **précisément** ce qui ne va pas : quel champ, quelle règle violée. Le client sait alors exactement quoi corriger.

> 💡 **Concept**
> Le code 422, c'est le **bagage refusé au contrôle**. La machine te dit non, t'explique pourquoi (« objet interdit dans tel compartiment »), et rien ne part tant que ce n'est pas corrigé. Tout ça sans que tu aies écrit un seul `if`.

> ⚠️ **Piège courant**
> Ne confonds pas **422** et **401**. Le 401 (module sécurité) dit « je ne sais pas qui tu es » (problème d'authentification). Le 422 dit « tes données sont mal formées » (problème de validation). Deux problèmes différents, deux codes différents.

### ✅ Ce qu'il faut retenir

- On **ne fait jamais confiance au client** : toute donnée entrante doit être validée.
- **Pydantic** valide automatiquement à partir d'une simple description ; on déclare les règles une fois.
- Un **modèle** (SQLAlchemy) décrit une table ; un **schéma** (Pydantic) décrit le contrat d'API. On les sépare exprès pour ne pas exposer l'interne (comme le mot de passe haché).
- On distingue les schémas **Create**, **Update** (souvent tout optionnel = mise à jour partielle) et **Read** (la sortie filtrée).
- `Field(...)` impose des contraintes : `min_length`, `max_length`, `ge` (≥), `le` (≤) ; `EmailStr` valide un email ; `Optional[...]` rend un champ facultatif.
- `ConfigDict(from_attributes=True)` permet de construire un schéma directement depuis un objet SQLAlchemy ; `response_model` **filtre la sortie** pour ne jamais renvoyer un champ sensible.
- Les schémas peuvent **hériter** (`MealListItem`, `MealDetail` héritent de `MealRead`) et **s'imbriquer** (schéma dans schéma, listes de schémas).
- Une donnée invalide déclenche automatiquement une erreur **422**, distincte du **401** d'authentification.
- `password` est limité à **72** caractères car c'est la limite technique de bcrypt.

### 📝 Exercices de révision

1. Explique avec tes mots la différence entre un **modèle** et un **schéma**, et donne une raison concrète de les séparer.
2. Dans `UserCreate`, quels champs sont obligatoires et lesquels sont optionnels ? Comment le reconnaît-on dans le code ?
3. Pourquoi `UserRead` ne contient-il pas le champ du mot de passe ? Quel mécanisme de la route renforce cette protection ?
4. Que signifient `ge` et `le` ? Récris en français la règle imposée par `valeur: int = Field(ge=1, le=5)`.
5. Que fait `ConfigDict(from_attributes=True)` ? Pourquoi en a-t-on besoin pour renvoyer un objet venant de la base ?
6. `MealListItem` hérite de `MealRead`. Quels champs supplémentaires ajoute-t-il, et pourquoi parle-t-on d'« enrichissement » ?
7. Un client envoie un repas avec `prix_par_personne = -5`. Quel code d'erreur reçoit-il, et à quel moment précis la requête est-elle rejetée ?
