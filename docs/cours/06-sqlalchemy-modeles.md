## Module 6 — L'ORM SQLAlchemy et les modèles (les tables en objets Python)

Dans ce module, tu vas apprendre à décrire les "tables" de ta base de données… sans écrire une seule ligne de SQL. On va utiliser un outil qui s'appelle un **ORM**. C'est l'un des concepts les plus importants pour comprendre comment fonctionne le backend de "CuisineEnsemble".

### Qu'est-ce qu'un ORM ?

Un **ORM** (Object-Relational Mapping, en français "correspondance objet-relationnel") est un traducteur automatique entre deux mondes :

- Le monde de **Python**, où l'on manipule des **objets** (des variables qui ont des attributs et des méthodes).
- Le monde de la **base de données**, où l'information est rangée dans des **tables** (des grilles avec des lignes et des colonnes), et où l'on parle le langage **SQL**.

> 💡 **Concept**
> L'ORM établit une correspondance simple et constante :
> - une **classe** Python correspond à une **table** de la base ;
> - un **objet** (une instance de la classe) correspond à une **ligne** de la table ;
> - un **attribut** de l'objet correspond à une **colonne**.
> Retiens ces trois équivalences, elles expliquent tout le reste du module.

**Analogie.** Imagine un carnet d'adresses en papier (la table). Chaque page est une fiche (une ligne), et chaque fiche a toujours les mêmes cases : nom, téléphone, email (les colonnes). L'ORM, c'est un assistant à qui tu dis "ajoute une fiche pour Marie" en français, et qui, lui, va remplir le carnet correctement à ta place. Tu ne touches jamais directement le carnet.

**Pourquoi c'est utile ?** Comparons les deux façons d'ajouter un utilisateur.

En SQL brut, tu devrais écrire à la main :

```sql
INSERT INTO users (nom, email) VALUES ('Marie', 'marie@mail.com');
```

Avec l'ORM SQLAlchemy, tu écris du Python normal :

```python
nouvel_utilisateur = User(nom="Marie", email="marie@mail.com")
db.add(nouvel_utilisateur)
```

> 💡 **Concept**
> L'ORM apporte trois bénéfices majeurs :
> 1. **Tu restes en Python** : pas besoin de jongler entre deux langages.
> 2. **Sécurité** : l'ORM échappe automatiquement les valeurs, ce qui évite les attaques par "injection SQL".
> 3. **Portabilité** : le même code Python fonctionne avec PostgreSQL, SQLite, etc., car l'ORM génère le SQL adapté.

Dans "CuisineEnsemble", la bibliothèque ORM s'appelle **SQLAlchemy**, et la base de données est **PostgreSQL**.

### La classe `Base`, le parent de tous les modèles

Chaque modèle (chaque table) est une **classe Python** qui hérite d'une classe spéciale appelée `Base`. On dit "hérite" car la classe `User` est écrite `class User(Base)` : elle reçoit en cadeau tous les pouvoirs de `Base`, notamment celui de savoir se transformer en table SQL. Nous verrons d'où vient `Base` dans le Module 7. Pour l'instant, retiens : **tout modèle commence par `class NomDuModele(Base)`**.

### Le modèle `User` (la table des utilisateurs)

Étudions le fichier `models/user.py` ligne par ligne.

```python
class User(Base):
    __tablename__ = "users"
```

- `class User(Base):` déclare une nouvelle classe nommée `User` qui hérite de `Base`. Cette classe représente la table des utilisateurs.
- `__tablename__ = "users"` est un attribut spécial (les doubles tirets bas `__` signalent un nom réservé). Il indique à SQLAlchemy le **nom exact de la table** dans PostgreSQL : `users`. Sans cette ligne, SQLAlchemy ne saurait pas comment nommer la table.

```python
    id = Column(Integer, primary_key=True, index=True)
```

- `id` est le nom de la colonne, et donc de l'attribut de l'objet.
- `Column(...)` indique : "ceci est une colonne de la table".
- `Integer` est le **type** : un nombre entier (1, 2, 3…).
- `primary_key=True` désigne la **clé primaire** : l'identifiant unique de chaque ligne. PostgreSQL remplit cette colonne tout seul, en comptant 1, 2, 3… à chaque nouvelle ligne.
- `index=True` crée un **index**, c'est-à-dire un répertoire interne qui accélère les recherches sur cette colonne.

> 💡 **Concept**
> Un **index** est comme l'index alphabétique à la fin d'un livre. Sans index, pour trouver un mot, tu lis tout le livre page par page. Avec l'index, tu vas directement à la bonne page. Cela rend les recherches beaucoup plus rapides.

```python
    nom = Column(String(100), nullable=False)
```

- `String(100)` est un texte court d'au maximum **100 caractères**. Le chiffre est une limite de taille.
- `nullable=False` signifie "cette colonne ne peut **pas** être vide". `null` veut dire "rien". Donc `nullable=False` = "obligatoire". Tout utilisateur **doit** avoir un nom.

```python
    email = Column(String(255), unique=True, nullable=False, index=True)
```

- `String(255)` : texte jusqu'à 255 caractères (taille courante pour un email).
- `unique=True` : deux utilisateurs ne peuvent **pas** avoir le même email. PostgreSQL refusera un doublon.
- `nullable=False` : l'email est obligatoire.
- `index=True` : on cherche souvent un utilisateur par son email (à la connexion), donc on accélère ces recherches.

```python
    hashed_password = Column(String(255), nullable=False)
```

- On stocke le mot de passe **haché** (transformé en une suite illisible), jamais en clair. Le nom de la colonne le rappelle : `hashed_password`. C'est obligatoire (`nullable=False`).

> ⚠️ **Piège courant**
> On ne stocke **jamais** un mot de passe en clair dans la base. On stocke son empreinte ("hash"), impossible à inverser. La sécurité sera traitée dans un module dédié, mais le nom `hashed_password` te le rappelle dès maintenant.

```python
    contraintes_alimentaires = Column(ARRAY(String), nullable=True)
```

- `ARRAY(String)` est un type **spécial à PostgreSQL** : une **liste** de chaînes de caractères stockée dans une seule colonne. Exemple : `["végétarien", "sans gluten"]`.
- `nullable=True` : c'est **facultatif** (`True` = peut être vide). Un utilisateur peut ne déclarer aucune contrainte.

```python
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
```

- `Float` est un **nombre à virgule** (ex. `48.8566`). Latitude et longitude servent à situer l'utilisateur sur une carte. Facultatif (`nullable=True`).

Viennent ensuite les **relations**, qui ne sont pas des colonnes mais des **liens vers d'autres tables**.

```python
    meals_cuisines = relationship("Meal", back_populates="cuisinier", cascade="all, delete-orphan")
```

- `relationship("Meal", ...)` crée un attribut Python qui donnera la **liste des repas** cuisinés par cet utilisateur. Tu pourras écrire `mon_user.meals_cuisines` et obtenir directement ses repas.
- `back_populates="cuisinier"` indique que, de l'autre côté, le modèle `Meal` possède un attribut `cuisinier` qui pointe vers l'utilisateur. Les deux côtés se tiennent à jour mutuellement.
- `cascade="all, delete-orphan"` veut dire : si l'on supprime l'utilisateur, on supprime **aussi** tous ses repas. "delete-orphan" supprime un repas qui se retrouverait "orphelin" (détaché de son cuisinier).

> 💡 **Concept**
> Une **relation** (`relationship`) n'existe que côté Python : c'est un confort qui te permet de naviguer entre objets liés (`user.meals_cuisines`) sans écrire de requête. Le vrai lien physique dans la base, lui, est assuré par une **clé étrangère** (`ForeignKey`), que l'on verra dans `Meal`.

```python
    inscriptions = relationship("Registration", back_populates="convive", cascade="all, delete-orphan")
    messages = relationship("Message", back_populates="auteur", cascade="all, delete-orphan")
```

- Même principe : la liste des inscriptions de l'utilisateur (en tant que `convive`), et la liste de ses messages (en tant qu'`auteur`). La suppression de l'utilisateur emporte ses inscriptions et ses messages.

```python
    notes_donnees = relationship("Rating", foreign_keys="Rating.noteur_id", back_populates="noteur", cascade="all, delete-orphan")
    notes_recues = relationship("Rating", foreign_keys="Rating.note_id", back_populates="note", cascade="all, delete-orphan")
```

Ici, un même utilisateur est lié **deux fois** à la table des notes (`Rating`) : il peut **donner** des notes et en **recevoir**. SQLAlchemy ne peut pas deviner quel lien utiliser, donc on le précise :

- `foreign_keys="Rating.noteur_id"` : pour `notes_donnees`, on suit la colonne `noteur_id` (l'utilisateur qui note).
- `foreign_keys="Rating.note_id"` : pour `notes_recues`, on suit la colonne `note_id` (l'utilisateur noté).

> ⚠️ **Piège courant**
> Dès qu'une table pointe **deux fois** vers la même table (ici `users`), il faut absolument préciser `foreign_keys=...` dans chaque `relationship`. Sinon SQLAlchemy lève une erreur car il ne sait pas quel chemin emprunter.

### Le modèle `Meal` (la table des repas)

```python
class Meal(Base):
    __tablename__ = "meals"
    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
```

- `titre` : texte court obligatoire (max 200 caractères).
- `description = Column(Text, ...)` : le type `Text` est un texte **sans limite de longueur**, parfait pour une description détaillée. `nullable=True` = facultatif.

> 💡 **Concept**
> `String(n)` a une longueur maximale et convient aux champs courts (nom, titre). `Text` n'a pas de limite et convient aux contenus longs (description, message). Choisis selon la taille attendue.

```python
    date_heure = Column(DateTime(timezone=True), nullable=False)
```

- `DateTime(timezone=True)` stocke une **date et une heure**, avec le **fuseau horaire** (`timezone=True`). C'est essentiel : un repas à "20h00" doit savoir s'il s'agit de l'heure de Paris ou de Dakar. Obligatoire.

```python
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
```

- Position du repas. Ici **obligatoire** (`nullable=False`) : un repas a forcément un lieu.

```python
    prix_par_personne = Column(Numeric(10, 2), nullable=False)
```

- `Numeric(10, 2)` est le type recommandé pour l'**argent**. Il signifie : jusqu'à **10 chiffres au total**, dont **2 après la virgule** (les centimes). Exemple : `12.50`.

> ⚠️ **Piège courant**
> N'utilise **jamais** `Float` pour de l'argent : les nombres à virgule flottante font de petites erreurs d'arrondi (`0.1 + 0.2` ne donne pas exactement `0.3`). `Numeric(10, 2)` est exact au centime près.

```python
    nombre_max_convives = Column(Integer, nullable=False)
    allergenes = Column(ARRAY(String), nullable=True)
    regimes_compatibles = Column(ARRAY(String), nullable=True)
```

- `nombre_max_convives` : un entier obligatoire (combien de personnes au maximum).
- `allergenes` et `regimes_compatibles` : des **listes** de textes (`ARRAY(String)`), facultatives. Ex. `["arachides", "lactose"]`.

```python
    cuisinier_id = Column(Integer, ForeignKey("users.id"), nullable=False)
```

- C'est la **clé étrangère**. `ForeignKey("users.id")` dit : "cette colonne contient l'`id` d'une ligne de la table `users`". C'est le lien **physique** qui rattache chaque repas à son cuisinier. `nullable=False` : un repas a toujours un cuisinier.

> 💡 **Concept**
> Une **clé étrangère** (`ForeignKey`) est l'inverse logique de la clé primaire : elle "pointe vers" la clé primaire d'une autre table. C'est elle qui crée le vrai lien entre deux tables dans la base. PostgreSQL refusera un `cuisinier_id` qui ne correspond à aucun utilisateur existant.

```python
    cuisinier = relationship("User", back_populates="meals_cuisines")
    inscriptions = relationship("Registration", back_populates="repas", cascade="all, delete-orphan")
    messages = relationship("Message", back_populates="repas", cascade="all, delete-orphan")
    notes = relationship("Rating", back_populates="repas", cascade="all, delete-orphan")
```

- `cuisinier` : l'objet `User` qui a créé ce repas. Note le couple : côté `User`, c'était `meals_cuisines` avec `back_populates="cuisinier"` ; ici c'est `cuisinier` avec `back_populates="meals_cuisines"`. Les deux se répondent.
- `inscriptions`, `messages`, `notes` : les listes liées à ce repas. Si le repas est supprimé, ces éléments le sont aussi (`cascade`).

### Le modèle `Registration` (la table des inscriptions)

```python
class Registration(Base):
    __tablename__ = "registrations"
    id = Column(Integer, primary_key=True, index=True)
    convive_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)
    statut = Column(String(20), nullable=False, default="en_attente")
```

Une inscription **relie** un convive (utilisateur) à un repas. C'est une "table de liaison".

- `convive_id` : clé étrangère vers `users.id` (qui s'inscrit).
- `repas_id` : clé étrangère vers `meals.id` (à quel repas).
- `statut = Column(String(20), nullable=False, default="en_attente")` : un texte court obligatoire. **`default="en_attente"`** donne une **valeur par défaut** : si on ne précise rien à la création, le statut vaut automatiquement `"en_attente"`.

```python
    convive = relationship("User", back_populates="inscriptions")
    repas = relationship("Meal", back_populates="inscriptions")
    __table_args__ = (UniqueConstraint("convive_id", "repas_id", name="uq_inscription_convive_repas"),)
```

- `convive` et `repas` : les objets liés, pour naviguer facilement.
- `__table_args__` est un attribut spécial qui regroupe les **contraintes au niveau de la table** (et non d'une seule colonne).
- `UniqueConstraint("convive_id", "repas_id", ...)` impose que le **couple** (convive, repas) soit **unique**. Autrement dit : un même utilisateur ne peut pas s'inscrire deux fois au même repas. Le `name=...` nomme la règle dans PostgreSQL.

> 💡 **Concept**
> `unique=True` rend **une colonne** unique. `UniqueConstraint(col1, col2)` rend **la combinaison** de plusieurs colonnes unique. Ici, le même convive peut s'inscrire à plusieurs repas, et un repas accueille plusieurs convives ; ce qui est interdit, c'est le doublon exact (même convive **et** même repas).

### Le modèle `Message` (la table des messages)

```python
class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    contenu = Column(Text, nullable=False)
    horodatage = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    auteur_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)
    auteur = relationship("User", back_populates="messages")
    repas = relationship("Meal", back_populates="messages")
```

- `contenu = Column(Text, nullable=False)` : le texte du message, long et obligatoire.
- `horodatage = Column(DateTime(timezone=True), nullable=False, server_default=func.now())` : la date et l'heure d'envoi. La nouveauté est **`server_default=func.now()`**.

> 💡 **Concept**
> `default=...` est une valeur calculée par **Python** au moment de créer l'objet. `server_default=func.now()` demande à **PostgreSQL lui-même** de mettre l'heure actuelle (`func.now()` = la fonction `now()` du serveur). Avantage : l'heure est fiable et identique pour tous, car c'est l'horloge du serveur de base de données qui fait foi.

- `auteur_id` et `repas_id` : clés étrangères vers l'auteur du message et le repas concerné.
- `auteur` et `repas` : les objets liés correspondants.

### Le modèle `Rating` (la table des notes)

```python
class Rating(Base):
    __tablename__ = "ratings"
    id = Column(Integer, primary_key=True, index=True)
    valeur = Column(Integer, nullable=False)
    commentaire = Column(Text, nullable=True)
    noteur_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    note_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    repas_id = Column(Integer, ForeignKey("meals.id"), nullable=False)
```

- `valeur` : la note, un entier obligatoire (de 1 à 5, voir plus bas).
- `commentaire` : un texte libre facultatif.
- `noteur_id` : clé étrangère vers l'utilisateur qui **donne** la note.
- `note_id` : clé étrangère vers l'utilisateur qui **reçoit** la note. (Les deux pointent vers `users.id` — c'est le cas du "double lien" vu plus haut.)
- `repas_id` : le repas concerné par la note.

```python
    noteur = relationship("User", foreign_keys=[noteur_id], back_populates="notes_donnees")
    note = relationship("User", foreign_keys=[note_id], back_populates="notes_recues")
    repas = relationship("Meal", back_populates="notes")
```

- Comme on a deux liens vers `users`, on répète `foreign_keys=[noteur_id]` et `foreign_keys=[note_id]` pour lever toute ambiguïté. Ils répondent aux `notes_donnees` et `notes_recues` du modèle `User`.

```python
    __table_args__ = (
        CheckConstraint("valeur >= 1 AND valeur <= 5", name="ck_rating_valeur_1_5"),
        UniqueConstraint("noteur_id", "note_id", "repas_id", name="uq_rating_noteur_note_repas"),
    )
```

- `CheckConstraint("valeur >= 1 AND valeur <= 5", ...)` est une **règle de validation** vérifiée par PostgreSQL : la note doit être **entre 1 et 5**. Toute valeur hors de cet intervalle est refusée par la base elle-même.
- `UniqueConstraint("noteur_id", "note_id", "repas_id", ...)` : le **trio** (qui note, qui est noté, pour quel repas) doit être unique. On ne peut donc pas noter deux fois la même personne pour le même repas.

> ✅ **À retenir**
> `CheckConstraint` est un garde-fou côté base : même si du code mal écrit essayait d'enregistrer une note de 7, PostgreSQL refuserait. C'est une sécurité supplémentaire, au plus près des données.

### Le fichier `__init__.py` qui rassemble les modèles

Les modèles sont écrits dans des fichiers séparés (`user.py`, `meal.py`, etc.) pour rester lisibles. Mais SQLAlchemy doit **connaître tous les modèles** pour relier correctement les `relationship` entre eux. Le fichier `models/__init__.py` sert de point de rassemblement : il **importe** chaque modèle, de sorte qu'en important le paquet `models`, toutes les classes sont chargées d'un coup et leurs relations résolues.

> ⚠️ **Piège courant**
> Si un modèle n'est jamais importé, SQLAlchemy l'ignore : la table ne sera pas créée et les `relationship` qui pointent vers lui échoueront avec une erreur du type "classe inconnue". Le `__init__.py` évite cet oubli en important tout au même endroit.

> 📝 **Exercice**
> Dans le modèle `Meal`, repère : (1) une colonne obligatoire, (2) une colonne facultative, (3) une clé étrangère, (4) une relation. Écris à côté de chacune la ligne exacte du code correspondant.

### ✅ Ce qu'il faut retenir

- Un **ORM** traduit entre objets Python et tables SQL : **classe = table**, **objet = ligne**, **attribut = colonne**.
- Chaque modèle hérite de `Base` et déclare son `__tablename__`.
- Les **types** courants : `Integer`, `String(n)` (texte court), `Text` (texte long), `Float` (virgule), `DateTime(timezone=True)` (date/heure), `Numeric(10, 2)` (argent, exact), `ARRAY(String)` (liste PostgreSQL).
- Les **options de colonne** : `primary_key=True`, `nullable` (obligatoire/facultatif), `unique=True`, `index=True`, `default` (Python) et `server_default=func.now()` (base).
- `ForeignKey` crée le lien **physique** entre tables ; `relationship` offre la navigation **côté Python**, avec `back_populates`, `cascade="all, delete-orphan"`, et `foreign_keys` quand il y a un double lien.
- Les contraintes de table dans `__table_args__` : `UniqueConstraint` (unicité d'une combinaison) et `CheckConstraint` (validation de valeur).
- Le `__init__.py` importe tous les modèles pour que SQLAlchemy les connaisse et résolve les relations.

### 📝 Exercices de révision

1. Explique avec tes propres mots les trois équivalences fondamentales de l'ORM.
2. Pourquoi `prix_par_personne` utilise-t-il `Numeric(10, 2)` plutôt que `Float` ? Donne l'argument précis.
3. Quelle est la différence entre `nullable=False` et `unique=True` ? Donne un exemple de colonne pour chacun dans le projet.
4. Dans `Registration`, à quoi sert `UniqueConstraint("convive_id", "repas_id", ...)` ? Que se passe-t-il si un utilisateur essaie de s'inscrire deux fois au même repas ?
5. Pourquoi le modèle `Rating` doit-il préciser `foreign_keys=[noteur_id]` et `foreign_keys=[note_id]` dans ses relations ?
6. Quelle est la différence entre `default="en_attente"` (dans `Registration`) et `server_default=func.now()` (dans `Message`) ?
