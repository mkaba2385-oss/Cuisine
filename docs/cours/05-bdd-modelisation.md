## Module 5 — Les bases de données relationnelles et la modélisation

Dans le module précédent, nous avons appelé la base de données le « garde-manger » du projet. Il est temps d'ouvrir ce garde-manger et de comprendre comment on y range les choses pour les retrouver facilement. C'est l'un des sujets les plus importants : si les données sont mal rangées, toute l'application en souffre.

### Qu'est-ce qu'une base de données ?

Une **base de données** est un endroit conçu pour **stocker des informations de façon organisée**, et surtout pour les **retrouver vite** et **sans erreur**, même quand il y en a des millions.

**Analogie : un classeur d'archives.** Pense à une grande armoire de bureau remplie de tiroirs et de fiches bien étiquetées. Tu peux ajouter une fiche, en retirer une, en corriger une, ou retrouver toutes les fiches d'un certain type en quelques secondes. Une base de données fait pareil, mais en numérique et à très grande échelle.

> 💡 **Concept**
> Une base de données n'est pas un simple fichier où l'on écrit en vrac. C'est un système **structuré** qui garantit que les données restent **cohérentes** et **rapides à interroger**.

**Pourquoi ne pas tout mettre dans un fichier texte ?** Parce qu'un fichier texte ne sait pas vérifier les erreurs, ne sait pas relier les informations entre elles, et devient horriblement lent dès qu'il grossit. La base de données, elle, est faite pour ça.

### Pourquoi « relationnelle » ?

Notre base est **relationnelle**. Cela veut dire qu'elle est organisée en **tables** que l'on peut **relier** les unes aux autres. Le mot « relationnelle » vient justement de ces **relations** entre les tables.

**Analogie.** Au lieu d'une seule liste géante qui mélange tout (les utilisateurs, leurs repas, leurs messages…), on fait **plusieurs petites listes spécialisées** et on les **connecte**. Une liste pour les utilisateurs, une pour les repas, etc. C'est plus propre et on évite de répéter les mêmes informations partout.

### Une table = un tableur

Le concept clé est simple : **une table ressemble à une feuille de tableur** (comme Excel ou Google Sheets).

- Les **colonnes** sont les types d'informations (nom, email, date…).
- Les **lignes** sont les entrées concrètes (un utilisateur, un repas…).

```
   TABLE users
   ┌──────┬─────────────┬─────────────────────┐
   │  id  │   nom       │      email          │   <- colonnes
   ├──────┼─────────────┼─────────────────────┤
   │  1   │   Awa       │   awa@mail.fr       │   <- une ligne = un utilisateur
   │  2   │   Karim     │   karim@mail.fr     │
   │  3   │   Léa       │   lea@mail.fr       │
   └──────┴─────────────┴─────────────────────┘
```

> 💡 **Concept**
> Une **colonne** = une caractéristique. Une **ligne** (aussi appelée *enregistrement*) = un élément complet décrit par toutes ses colonnes.

### La clé primaire : l'identifiant unique

Regarde la colonne `id` ci-dessus. C'est la **clé primaire**. C'est un numéro **unique** qui identifie chaque ligne sans ambiguïté possible.

**Analogie : le numéro de sécurité sociale.** Deux personnes peuvent s'appeler « Karim Diallo », mais leur numéro est différent. Grâce à l'`id`, on ne confond jamais deux lignes, même si tout le reste se ressemble.

> ✅ **À retenir**
> Chaque table a une **clé primaire** (souvent appelée `id`), unique pour chaque ligne. C'est l'étiquette qui permet de désigner une ligne précise.

### La clé étrangère : relier les tables

Comment dire « ce repas a été créé par Awa » ? On utilise une **clé étrangère** : c'est une colonne qui **pointe vers la clé primaire d'une autre table**.

```
   TABLE meals
   ┌──────┬──────────────┬───────────────┐
   │  id  │   titre      │   cook_id     │   <- cook_id = clé étrangère vers users.id
   ├──────┼──────────────┼───────────────┤
   │  10  │  Couscous    │      1        │   <- créé par l'utilisateur 1 (Awa)
   │  11  │  Tajine      │      2        │   <- créé par l'utilisateur 2 (Karim)
   └──────┴──────────────┴───────────────┘
```

La colonne `cook_id` vaut `1`, donc ce repas appartient à l'utilisateur dont l'`id` est `1` dans la table `users`. C'est le **fil** qui relie les deux tables.

> 💡 **Concept**
> **Clé primaire** = mon identité dans ma propre table. **Clé étrangère** = une référence vers l'identité de quelqu'un dans une autre table.

### Relation un-à-plusieurs

Un cuisinier peut créer **plusieurs** repas, mais chaque repas n'a **qu'un seul** cuisinier. C'est une relation **un-à-plusieurs** (un côté « un », un côté « plusieurs »).

```
   users (1) ───────< (plusieurs) meals
   "un cuisinier"        "plusieurs repas"
```

On la réalise simplement avec une clé étrangère `cook_id` dans la table `meals`, comme on vient de le voir.

### Relation plusieurs-à-plusieurs

Maintenant, c'est plus subtil. Un **convive** peut s'inscrire à **plusieurs** repas, ET un **repas** peut accueillir **plusieurs** convives. Les deux côtés sont « plusieurs » : c'est une relation **plusieurs-à-plusieurs**.

On ne peut pas la représenter avec une seule clé étrangère. On crée donc une **table d'association** au milieu, qui note chaque couple (convive, repas) :

```
   users          registrations           meals
   (convives)     (table d'association)   (repas)
      │                  │                   │
      │   user_id ───────┤                   │
      │                  ├─────── meal_id ───┤
```

Chaque ligne de `registrations` dit : « tel utilisateur est inscrit à tel repas ». Pour s'inscrire à trois repas, on crée trois lignes.

> 💡 **Concept**
> Une **table d'association** (ou table de jointure) sert de pont entre deux tables. Chacune de ses lignes relie un élément de gauche à un élément de droite.

### Les contraintes d'intégrité

Une base de données peut **refuser** les données fausses, grâce aux **contraintes d'intégrité**. Ce sont des règles que la base fait respecter automatiquement.

- **NOT NULL** : « cette colonne ne peut pas être vide ». Exemple : un utilisateur **doit** avoir un email.
- **UNIQUE** : « cette valeur ne peut apparaître qu'une fois ». Exemple : deux comptes ne peuvent pas avoir le même email.
- **CHECK** : « cette valeur doit respecter une condition ». Exemple : une note doit être comprise entre 1 et 5.

> ⚠️ **Piège courant**
> On croit souvent qu'il suffit de vérifier les données dans le code. C'est utile, mais **insuffisant** : seule une contrainte dans la base **garantit** qu'aucune donnée invalide ne s'y glissera, quoi qu'il arrive.

### Les index : accélérer les recherches

Un **index** est un dispositif qui accélère les recherches dans une table, sans changer les données.

**Analogie : l'index d'un livre.** Pour trouver un mot dans un gros livre, tu ne lis pas toutes les pages : tu vas à l'index alphabétique à la fin, qui te donne directement la bonne page. Un index de base de données fait exactement ça pour retrouver des lignes en un éclair.

> ✅ **À retenir**
> Les clés primaires et les colonnes souvent recherchées sont indexées. L'index **accélère la lecture** au prix d'un tout petit ralentissement à l'écriture. C'est presque toujours un bon échange.

### Le schéma réel de CuisineEnsemble

Notre projet utilise **5 tables**. Voici leur rôle :

- **users** : les comptes (clé primaire `id`, email **UNIQUE** et **NOT NULL**).
- **meals** : les repas, chacun rattaché à un cuisinier (clé étrangère vers `users`).
- **registrations** : la **table d'association** convive ⇄ repas. Elle porte une contrainte **UNIQUE sur (convive_id, repas_id)** pour qu'on ne puisse pas s'inscrire deux fois au même repas.
- **messages** : les messages du chat, reliés à un repas et à un auteur.
- **ratings** : les notes. Cette table est spéciale : elle a **deux clés étrangères vers `users`** — `noteur_id` (qui donne la note) et `note_id` (qui la reçoit). Elle impose un **CHECK : valeur entre 1 et 5**, et un **UNIQUE sur (noteur_id, note_id, repas_id)** pour qu'on ne note pas deux fois la même personne pour le même repas.

### Le diagramme entité-relation

Voici comment ces 5 tables se relient (les `>` et `<` montrent le côté « plusieurs ») :

```
        ┌─────────────────────┐
        │       USERS         │
        │  id (PK)            │
        │  email (UNIQUE)     │
        └───┬───┬───┬─────┬───┘
            │   │   │     │
   cook_id  │   │   │     │  noteur_id / note_id
            │   │   │     │  (DEUX liens vers users)
            ▼   │   │     ▼
   ┌────────────┐   │   ┌───────────────────────────┐
   │   MEALS    │   │   │         RATINGS           │
   │  id (PK)   │   │   │  id (PK)                  │
   │  cook_id   │◄──┼───│  repas_id (FK -> meals)   │
   └──┬──────┬──┘   │   │  noteur_id (FK -> users)  │
      │      │      │   │  note_id   (FK -> users)  │
      │      │      │   │  CHECK valeur 1..5        │
      │      │      │   │  UNIQUE(noteur,note,repas)│
      │      │      │   └───────────────────────────┘
      │      │      │
      │      ▼      ▼
      │   ┌──────────────────────────┐
      │   │     REGISTRATIONS        │   (table d'association)
      │   │  id (PK)                 │
      │   │  convive_id (FK->users)  │
      │   │  repas_id   (FK->meals)  │
      │   │  UNIQUE(convive_id,      │
      │   │         repas_id)        │
      │   └──────────────────────────┘
      │
      ▼
   ┌──────────────────────────┐
   │        MESSAGES          │
   │  id (PK)                 │
   │  repas_id (FK -> meals)  │
   │  auteur_id (FK -> users) │
   └──────────────────────────┘
```

> 💡 **Concept**
> Ce dessin s'appelle un **diagramme entité-relation** (ER). Les boîtes sont les tables (entités) ; les flèches sont les relations établies par les clés étrangères.

### SQL : le langage des bases de données

Pour parler à la base, on utilise le langage **SQL** (« Structured Query Language »). Quatre verbes couvrent l'essentiel :

- **SELECT** : lire / retrouver des données (« montre-moi les repas »).
- **INSERT** : ajouter une nouvelle ligne (« crée ce repas »).
- **UPDATE** : modifier une ligne existante (« change le titre »).
- **DELETE** : supprimer une ligne (« annule cette inscription »).

> ✅ **À retenir**
> Dans notre projet, on écrira **rarement** du SQL à la main. Un outil appelé **ORM** (vu au module suivant) traduira automatiquement notre code Python en SQL. Mais comprendre ces quatre verbes aide à savoir ce qui se passe en coulisses.

### Le calcul de réputation : un usage typique d'agrégation

La table `ratings` permet de calculer la **réputation** d'un utilisateur. On veut deux choses : la **moyenne** des notes reçues, et le **nombre** de notes reçues.

```
   Notes reçues par Karim (note_id = 2) :   4, 5, 3
   -------------------------------------------------
   Nombre  = 3
   Moyenne = (4 + 5 + 3) / 3 = 4,0
```

Calculer une moyenne ou un total sur plusieurs lignes s'appelle une **agrégation** : on « agrège » (on regroupe) beaucoup de valeurs en un seul résultat.

> ⚠️ **Piège courant**
> La réputation ne se stocke pas « en dur » dans la table `users` : on la **recalcule** à partir des `ratings`. Ainsi, dès qu'une nouvelle note arrive, la réputation est toujours juste, sans risque d'oublier de la mettre à jour.

### ✅ Ce qu'il faut retenir

- Une **base de données** range les informations pour les retrouver vite et sans erreur.
- **Relationnelle** = organisée en **tables** que l'on **relie** entre elles.
- Une **table** = un tableur : **colonnes** (caractéristiques) et **lignes** (enregistrements).
- La **clé primaire** (`id`) identifie chaque ligne de façon unique ; la **clé étrangère** pointe vers une autre table.
- **Un-à-plusieurs** : une clé étrangère suffit (un cuisinier → plusieurs repas). **Plusieurs-à-plusieurs** : il faut une **table d'association** (registrations).
- Les **contraintes** (NOT NULL, UNIQUE, CHECK) garantissent des données valides ; les **index** accélèrent les recherches.
- CuisineEnsemble a **5 tables** : users, meals, registrations, messages, ratings.
- **SQL** (SELECT/INSERT/UPDATE/DELETE) parle à la base, mais l'**ORM** l'écrira pour nous.
- La **réputation** est une **agrégation** (moyenne + nombre) calculée à partir de `ratings`.

### 📝 Exercices de révision

1. Explique avec tes mots la différence entre une **clé primaire** et une **clé étrangère**.
2. La relation « un convive peut s'inscrire à plusieurs repas et un repas accueille plusieurs convives » est de quel type ? Quelle structure faut-il créer pour la représenter ?
3. À quoi sert la contrainte **UNIQUE sur (convive_id, repas_id)** dans `registrations` ?
4. Dans la table `ratings`, pourquoi y a-t-il **deux** clés étrangères vers `users` ? Que représente chacune ?
5. Quelle contrainte empêche d'enregistrer une note de 7 sur 5 ? Comment s'appelle ce type de contrainte ?
6. Cite les quatre verbes SQL de base et dis ce que fait chacun.
7. On a les notes reçues 5, 4, 4, 5. Calcule la réputation (moyenne et nombre). Comment appelle-t-on ce type de calcul sur plusieurs lignes ?
