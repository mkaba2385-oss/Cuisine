## Module 12 — Les migrations de base de données avec Alembic

Notre application « CuisineEnsemble » stocke ses données dans une base PostgreSQL : des tables `users`, `meals`, `messages`, etc. Mais une application **évolue**. Un jour, on veut ajouter une colonne « photo de profil » aux utilisateurs. Le mois suivant, on veut interdire qu'un même utilisateur note deux fois le même repas. Comment **changer la structure** de la base, qui contient déjà de vraies données, sans tout casser et sans demander à chaque collègue de refaire les modifications à la main ? C'est exactement le problème que résout Alembic.

### Le problème : faire évoluer la base sans tout casser

> 💡 **Concept**
> La **structure** d'une base (les tables, les colonnes, les contraintes) s'appelle le **schéma**. Faire évoluer ce schéma au fil du temps, sur toutes les machines à la fois, est délicat : un oubli et l'application plante.

**Analogie.** Imagine un classeur partagé par toute une équipe. Si chacun réorganise les intercalaires dans son coin, plus personne ne s'y retrouve : Alice a ajouté un onglet « photos », Bob ne l'a pas, et le code de Bob cherche un onglet qui n'existe pas chez lui. Il faut **une seule procédure officielle** que tout le monde applique dans le même ordre.

**Pourquoi c'est grave.** Si le code attend une colonne `photo_url` mais que la base ne l'a pas encore, l'application plante. Et si on supprime une table par erreur, on perd des données pour de bon. On a besoin d'un système **fiable, versionné et réversible**.

### La solution : les migrations versionnées

> 💡 **Concept**
> Une **migration** est un petit fichier qui décrit **un changement précis** du schéma : « ajoute cette colonne », « crée cette table », « ajoute cette contrainte ». Chaque migration sait aussi **comment se défaire** (revenir en arrière).

**Analogie.** Alembic est un **« git de la base de données »**. De la même façon que git enregistre l'historique des modifications de ton code commit par commit, Alembic enregistre l'historique des modifications de ton schéma migration par migration. Et comme avec git, on peut avancer, reculer, et voir l'historique.

> ✅ **À retenir**
> Au lieu de modifier la base à la main, on écrit des **migrations**. Chacun applique les **mêmes** migrations, dans le **même** ordre. Toute l'équipe (et le serveur de production) a ainsi exactement la **même** structure.

### Le fichier de configuration : env.py

Alembic a besoin de deux informations : **où** se trouve la base, et **à quoi** le schéma doit ressembler. C'est le rôle du fichier `env.py`.

```python
from app.config import settings
from app.database import Base
from app import models  # enregistre toutes les tables sur Base.metadata
config.set_main_option("sqlalchemy.url", settings.database_url)
target_metadata = Base.metadata
```

Décortiquons chaque ligne.

- `from app.config import settings` : on récupère la **configuration** de l'application, qui contient notamment l'URL de connexion à la base. On évite ainsi de réécrire l'adresse de la base en double.
- `from app.database import Base` : `Base` est la classe parente de tous nos modèles SQLAlchemy. Elle possède un catalogue interne, `Base.metadata`, qui décrit **toutes les tables** déclarées dans le code.
- `from app import models` : cette ligne a l'air inutile (on n'utilise pas `models` directement), mais elle est **essentielle**. En important `models`, on **exécute** le code qui déclare les classes `User`, `Meal`, `Message`… ce qui les **enregistre** dans `Base.metadata`. Sans cet import, Alembic croirait qu'il n'y a aucune table.
- `config.set_main_option("sqlalchemy.url", settings.database_url)` : on dit à Alembic **où** se connecter, en réutilisant l'URL de la config.
- `target_metadata = Base.metadata` : on donne à Alembic la **photo de ce que le schéma devrait être** d'après le code. C'est ce qui permet l'**autogénération** : Alembic compare la base réelle à ce modèle et en déduit les changements.

> ⚠️ **Piège courant**
> Oublier la ligne `from app import models` est un piège classique. Alembic ne « voit » que les tables enregistrées sur `Base.metadata`. Si l'import manque, l'autogénération produit une migration **vide** ou propose de **supprimer** des tables qu'elle croit disparues. Toujours s'assurer que tous les modèles sont importés.

### Les commandes utiles

> 💡 **Concept**
> Le mot **`head`** désigne la **dernière** migration de l'historique, la plus récente. « Aller jusqu'à `head` », c'est appliquer tout ce qui manque.

Voici les quatre commandes du quotidien.

```bash
# 1) Appliquer toutes les migrations en attente jusqu'à la plus récente
alembic upgrade head

# 2) Créer une nouvelle migration en comparant le code à la base
alembic revision --autogenerate -m "ajout colonne photo"

# 3) Annuler la dernière migration appliquée (revenir d'un cran en arrière)
alembic downgrade -1

# 4) Afficher l'historique des migrations
alembic history
```

- `alembic upgrade head` : c'est la commande qu'on lance **après chaque mise à jour du code** ou **au premier démarrage**. Elle met la base au niveau attendu en appliquant, dans l'ordre, toutes les migrations qui manquent.
- `alembic revision --autogenerate -m "..."` : on l'utilise quand on **vient de modifier un modèle**. Alembic compare `Base.metadata` (le code) à la base réelle et **écrit pour nous** un fichier de migration décrivant la différence. Le `-m "..."` est un petit message, comme un message de commit.
- `alembic downgrade -1` : revient **un cran en arrière**. Pratique pour annuler une migration qu'on vient de tester.
- `alembic history` : montre la liste des migrations dans l'ordre, pour comprendre où on en est.

> ⚠️ **Piège courant**
> L'autogénération est une **aide**, pas un oracle. Elle détecte bien les ajouts/suppressions de colonnes, mais peut rater certaines subtilités (renommages, certains changements de type). **Relis toujours** le fichier généré avant de l'appliquer.

### Le dossier alembic/versions/

Toutes les migrations vivent dans le dossier `alembic/versions/`. **Un fichier = un changement.** Chaque fichier porte un identifiant unique et contient deux fonctions :

- `upgrade()` : ce qu'il faut faire pour **appliquer** le changement (créer la table, ajouter la colonne…).
- `downgrade()` : ce qu'il faut faire pour **annuler** ce même changement (le miroir de `upgrade`).

Les migrations sont **chaînées** : chacune sait quelle est sa « parente » (celle qui doit être appliquée juste avant). Cela garantit qu'elles s'exécutent toujours dans le bon ordre, comme une suite de wagons accrochés les uns aux autres.

> ✅ **À retenir**
> Dans ce projet, il existe déjà **deux migrations** dans `alembic/versions/` :
> 1. la **création des tables initiales** (`users`, `meals`, `messages`, etc.) ;
> 2. l'ajout d'une **contrainte d'unicité sur les notes** (un utilisateur ne peut noter un repas qu'une seule fois).
> Ces deux fichiers font partie du dépôt git : chaque personne qui clone le projet et lance `alembic upgrade head` obtient exactement la même base.

### L'erreur classique : « relation does not exist »

Tôt ou tard, tu verras ce message d'erreur :

```text
relation "users" does not exist
```

> 💡 **Concept**
> En PostgreSQL, le mot **« relation »** signifie tout simplement **« table »**. Ce message veut donc dire : « la table `users` n'existe pas ».

Pourquoi ? Presque toujours pour la même raison : **les migrations n'ont pas été appliquées**. Le code essaie de lire la table `users`, mais la base est encore vide parce qu'on a oublié de lancer `alembic upgrade head`.

> ⚠️ **Piège courant**
> Quand l'application plante avec `relation "..." does not exist` au démarrage, ne cherche pas un bug compliqué dans le code. Le réflexe n°1 est : **« ai-je lancé `alembic upgrade head` ? »**. Neuf fois sur dix, c'est ça.

### ✅ Ce qu'il faut retenir

- Le **schéma** est la structure de la base (tables, colonnes, contraintes) ; il doit **évoluer** proprement.
- Une **migration** décrit **un** changement du schéma et sait aussi l'**annuler**.
- Alembic est un **« git de la base »** : versionné, réversible, partagé par toute l'équipe.
- `env.py` récupère l'**URL** depuis `settings` et déclare `target_metadata = Base.metadata` pour l'**autogénération** ; l'import `from app import models` est **indispensable**.
- Commandes clés : `upgrade head` (appliquer), `revision --autogenerate -m "..."` (créer), `downgrade -1` (revenir), `history` (lister).
- Le dossier `alembic/versions/` contient **un fichier par changement** ; ce projet en a déjà **deux** (tables initiales, unicité des notes).
- `relation "users" does not exist` = **migrations non appliquées** : lance `alembic upgrade head`.

### 📝 Exercices de révision

> 📝 **Exercice**
> Explique l'analogie « Alembic = git de la base de données ». Cite trois choses qu'on peut faire avec git ET avec Alembic.

> 📝 **Exercice**
> Que se passerait-il si on retirait la ligne `from app import models` de `env.py` avant de lancer `alembic revision --autogenerate` ? Décris le résultat probable.

> 📝 **Exercice**
> Un collègue te dit : « Au démarrage, l'application affiche `relation "meals" does not exist` ». Quelle est la cause la plus probable et quelle commande lui conseilles-tu ?

> 📝 **Exercice**
> Tu viens d'ajouter une colonne `telephone` au modèle `User`. Donne, dans l'ordre, les deux commandes Alembic à exécuter pour que la base et le code soient à nouveau cohérents.
