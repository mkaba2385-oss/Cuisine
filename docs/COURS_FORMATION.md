# 🍲 CuisineEnsemble — Cours complet de développement web full-stack

### *Apprendre à lire et comprendre une vraie application, de zéro*

---

> **Support de formation — niveau grand débutant.**
> Ce document explique **l'intégralité** du projet CuisineEnsemble : chaque
> technologie, chaque fichier, chaque ligne de code importante. Il ne suppose
> **aucune** connaissance préalable en programmation. On part vraiment de zéro et
> on construit la compréhension brique par brique.

---

## Préface — à qui s'adresse ce cours et comment l'utiliser

**CuisineEnsemble** est une plateforme de **repas partagés de quartier** : un
habitant « cuisinier » propose un repas, d'autres s'y inscrivent comme
« convives », l'application calcule la répartition des coûts, propose un chat en
temps réel, une carte des repas, et un système de notation mutuelle.

Ce projet est **complet et réaliste** : il contient tout ce qu'on retrouve dans
une vraie application web professionnelle (authentification sécurisée, base de
données, API, temps réel, cartes, tests, conteneurisation). C'est donc un
**excellent terrain d'apprentissage**.

### Comment ce cours est organisé

Le cours est découpé en **21 modules**, regroupés en **6 grandes parties** :

| Partie | Modules | Sujet |
|---|---|---|
| **I. Les fondations** | 1 à 3 | Le web, Python, JavaScript — la culture de base |
| **II. Architecture & données** | 4 à 6 | Vue d'ensemble, bases de données, ORM |
| **III. Le backend** | 7 à 13 | Le « cerveau » : config, sécurité, API, temps réel, tests |
| **IV. Le frontend** | 14 à 18 | Ce que l'on voit : React, pages, cartes, PWA |
| **V. Industrialisation** | 19 | Docker et le déploiement |
| **VI. Synthèse** | 20 à 21 | Scénarios complets, glossaire, quiz, exercices |

### Conseils pour bien apprendre

> 💡 **Lisez dans l'ordre.** Chaque module s'appuie sur les précédents. Les
> premiers modules (web, Python, JavaScript) sont la **fondation** : ne les
> sautez pas, même s'ils paraissent généraux.

> 💡 **Gardez le cap mental.** Toute l'application n'est qu'un **va-et-vient** :
> *le frontend demande → le backend vérifie et répond → la base stocke*. Chaque
> fois que vous lisez un fichier, demandez-vous **où** il se situe dans ce
> va-et-vient.

> 💡 **Faites les exercices.** Chaque module se termine par un récapitulatif
> « ✅ Ce qu'il faut retenir » et des « 📝 Exercices ». Le module 21 propose en
> plus un **quiz corrigé** et un **projet fil rouge** pour s'entraîner à coder.

> ⚠️ **Ne cherchez pas à tout mémoriser.** Cherchez à **comprendre**. Les noms
> de fonctions et les détails reviennent naturellement à force de relire le code.

### Les pictogrammes utilisés

- 💡 **Concept** : une idée importante à bien saisir.
- ⚠️ **Piège courant** : une erreur fréquente à éviter.
- ✅ **À retenir** : l'essentiel en une phrase.
- 📝 **Exercice** : à faire pour s'entraîner.

### La pile technologique en un coup d'œil

| Couche | Technologies |
|---|---|
| **Frontend** | React + Vite, Bootstrap, Leaflet, PWA |
| **Backend** | Python + FastAPI (REST + WebSocket), JWT, bcrypt |
| **Base de données** | PostgreSQL + SQLAlchemy (ORM) + Alembic (migrations) |
| **Tests** | pytest |
| **Conteneurisation** | Docker + Docker Compose |

---

## Table des matières

### Partie I — Les fondations

- **Module 1** — Comprendre le développement web (sans aucun prérequis)
- **Module 2** — Les bases de Python (pour lire le backend)
- **Module 3** — JavaScript, JSON, HTML et CSS (pour lire le frontend)

### Partie II — Architecture & données

- **Module 4** — L'architecture du projet (vue d'ensemble)
- **Module 5** — Les bases de données relationnelles et la modélisation
- **Module 6** — L'ORM SQLAlchemy et les modèles (les tables en objets Python)

### Partie III — Le backend

- **Module 7** — Les fondations du backend : configuration et connexion
- **Module 8** — La sécurité : mots de passe et authentification par jeton
- **Module 9** — La validation des données avec Pydantic (les schémas)
- **Module 10** — FastAPI et les routeurs (le cœur de l'API)
- **Module 11** — Le temps réel : WebSocket et le chat de groupe
- **Module 12** — Les migrations de base de données avec Alembic
- **Module 13** — Les tests automatisés (pytest) et les données de démo (seed)

### Partie IV — Le frontend

- **Module 14** — React : les fondations (composants, état, hooks)
- **Module 15** — Structure du frontend : démarrage, routes, contexte, appels API
- **Module 16** — Les pages et composants métier
- **Module 17** — Cartes interactives : Leaflet, géolocalisation et géocodage
- **Module 18** — Vite et la PWA (application installable)

### Partie V — Industrialisation

- **Module 19** — Docker, Docker Compose et le déploiement

### Partie VI — Synthèse

- **Module 20** — Scénarios de bout en bout (tout relier)
- **Module 21** — Glossaire, quiz et pour aller plus loin

---

<div style="page-break-after: always;"></div>

# Partie I — Les fondations



<div style="page-break-after: always;"></div>

## Module 1 — Comprendre le développement web (sans aucun prérequis)

Bienvenue ! Dans ce tout premier module, on part vraiment de zéro. Tu n'as besoin de **rien** savoir en informatique. Pas de code à écrire ici. On va simplement comprendre comment fonctionne le web, avec des mots simples et beaucoup d'images du quotidien.

Tout au long du cours, on s'appuiera sur un projet fil rouge : **CuisineEnsemble**, une plateforme où les voisins d'un quartier proposent des repas faits maison et où d'autres voisins peuvent s'inscrire pour venir manger. À la fin de la formation, tu sauras comment une telle application est construite. Mais pour l'instant, on pose les fondations.

Prends ton temps. Lis chaque section tranquillement. Les concepts se construisent les uns sur les autres, comme des briques.

---

### 1.1 — Qu'est-ce qu'un programme ? Qu'est-ce que programmer ?

#### La définition simple

Un **programme**, c'est une suite d'instructions que l'ordinateur exécute, une par une, dans l'ordre. **Programmer**, c'est écrire ces instructions.

L'ordinateur est très rapide mais très bête. Il ne devine rien. Il fait *exactement* ce qu'on lui dit, ni plus, ni moins.

#### L'analogie de la recette de cuisine

Imagine une recette de gâteau :

1. Préchauffer le four à 180°C.
2. Mélanger 200g de farine et 3 œufs.
3. Ajouter le sucre.
4. Verser dans un moule.
5. Cuire 30 minutes.

C'est exactement ça, un programme. Une liste d'étapes précises, dans un ordre précis. Si tu inverses « cuire » et « verser dans le moule », ça ne marche pas. L'ordinateur, comme un cuisinier qui suit la recette à la lettre, ne corrige pas tes erreurs : il fait ce qui est écrit.

> 💡 **Concept**
> Un programme = une recette pour l'ordinateur. Tu écris les étapes, la machine les suit dans l'ordre, sans rien improviser.

#### Pourquoi c'est utile

Parce que ça permet de faire faire à la machine des tâches répétitives, des calculs, ou de gérer des informations pour des milliers de personnes en même temps. CuisineEnsemble est un grand ensemble de programmes qui, ensemble, permettent d'afficher des repas, d'inscrire des voisins et de discuter en direct.

> ✅ **À retenir**
> Programmer, ce n'est pas être un génie des maths. C'est savoir décomposer un problème en petites étapes claires.

---

### 1.2 — Internet et le Web : ce n'est pas la même chose !

Beaucoup de gens confondent « Internet » et « le Web ». Voyons la différence.

#### Internet : le réseau

**Internet**, c'est le réseau physique mondial qui relie les ordinateurs entre eux. Des câbles, des antennes, des câbles sous-marins qui traversent les océans. C'est la **route**.

#### Le Web : ce qui circule dessus

**Le Web** (les sites, les pages, les applications), c'est l'un des nombreux services qui *circulent* sur Internet. C'est la **voiture** qui roule sur la route.

> 💡 **Concept**
> Internet = les routes. Le Web = un type de véhicule qui emprunte ces routes. L'e-mail, les jeux en ligne, les appels vidéo utilisent aussi les routes d'Internet, mais ce ne sont pas « le Web ».

#### Les serveurs

Un **serveur** est simplement un ordinateur, allumé en permanence, dont le rôle est de **répondre aux demandes** d'autres ordinateurs. Le site CuisineEnsemble « vit » sur un serveur quelque part : un ordinateur qui attend qu'on lui demande des repas pour les envoyer.

#### L'adresse IP : le numéro de chaque machine

Chaque machine connectée à Internet possède une **adresse IP**. C'est un numéro unique, un peu comme un numéro de téléphone ou une adresse postale. Exemple : `192.168.1.10`.

Pour qu'un ordinateur en contacte un autre, il a besoin de son adresse IP.

#### Le nom de domaine et le DNS : l'annuaire

Personne ne retient des numéros comme `142.250.179.110`. C'est pourquoi on utilise des **noms de domaine** : `cuisine-ensemble.fr`, `google.com`, etc. Plus facile à mémoriser !

Mais l'ordinateur, lui, a besoin de l'adresse IP. Comment passer du nom au numéro ? Grâce au **DNS** (Domain Name System).

> 💡 **Concept**
> Le DNS est l'**annuaire géant** d'Internet. Tu lui donnes un nom (`cuisine-ensemble.fr`), il te rend le numéro (l'adresse IP). Exactement comme un annuaire téléphonique : tu cherches « Pizzeria du coin », tu obtiens le numéro de téléphone.

#### Le port : la bonne porte de l'immeuble

Une adresse IP désigne une machine. Mais une même machine peut faire tourner **plusieurs programmes en même temps**. Comment savoir auquel on s'adresse ? Grâce au **port**.

Un port est un numéro qui désigne un programme précis sur une machine. Si l'adresse IP est l'adresse de l'immeuble, le port est le **numéro de l'appartement**.

Dans le projet CuisineEnsemble, on utilise plusieurs ports :

- **5173** : le **frontend** (l'interface React, ce que tu vois dans ton navigateur).
- **8000** : le **backend** (le programme Python/FastAPI qui gère la logique et les données).
- **5432** : la **base de données** PostgreSQL (là où sont stockées toutes les informations).

Donc pendant le développement, ton navigateur ira frapper à la porte `5173` pour l'interface, qui elle-même ira parler à la porte `8000` pour récupérer les repas, et le `8000` ira parler à la porte `5432` pour lire les données.

```
   Une seule machine (ton ordinateur)
   ┌─────────────────────────────────────┐
   │  Porte 5173 → Frontend (React)       │
   │  Porte 8000 → Backend (FastAPI)      │
   │  Porte 5432 → Base de données (PG)   │
   └─────────────────────────────────────┘
```

> ⚠️ **Piège courant**
> Si tu lances le frontend mais pas le backend, l'interface s'affichera... mais aucun repas n'apparaîtra. C'est comme un immeuble où l'appartement 5173 est ouvert mais l'appartement 8000 est vide : personne ne répond.

> ✅ **À retenir**
> Adresse IP = quelle machine. Port = quel programme sur cette machine. Nom de domaine = un nom facile que le DNS traduit en adresse IP.

---

### 1.3 — Le navigateur : que fait-il vraiment ?

Le **navigateur** (Chrome, Firefox, Safari, Edge...) est le programme que tu utilises pour aller sur le web. Mais que fait-il exactement ? Trois choses, en boucle :

1. **Demander** : tu tapes une adresse ou tu cliques sur un lien, il envoie une demande.
2. **Recevoir** : le serveur lui renvoie une réponse (le contenu de la page).
3. **Afficher** : il transforme cette réponse en quelque chose de joli et lisible à l'écran.

#### L'analogie du facteur curieux

Imagine un facteur très efficace. Tu lui dis : « Va chercher le menu du restaurant CuisineEnsemble. » Il part, frappe à la bonne porte, récupère le menu, revient, et te le présente bien mis en page sur la table. Voilà le navigateur.

> 💡 **Concept**
> Le navigateur ne « contient » pas les sites. Il va les **chercher** sur des serveurs, à chaque visite. C'est pour ça qu'il te faut une connexion Internet.

#### Pourquoi c'est utile

Le navigateur cache toute la complexité. Tu n'as pas à connaître les adresses IP ni les ports : tu tapes une adresse lisible, il s'occupe du reste.

---

### 1.4 — Client et serveur : l'analogie du restaurant

Voici l'un des concepts les plus importants du module. Le web fonctionne sur un modèle **client / serveur**.

- Le **client** est celui qui **demande** quelque chose.
- Le **serveur** est celui qui **répond**.

#### L'analogie du restaurant

Imagine un restaurant :

- **Le client à table** = ton **navigateur**. Il passe commande.
- **Le serveur (la personne qui prend la commande)** = le **backend** (le programme Python/FastAPI). Il reçoit la demande, va la traiter.
- **La cuisine** = la **base de données** (PostgreSQL). C'est là que sont rangés tous les ingrédients (les informations).

Le déroulement :

1. Le client demande au serveur : « Je voudrais la liste des plats du jour. »
2. Le serveur va en cuisine chercher les plats disponibles.
3. La cuisine donne les ingrédients (les données).
4. Le serveur revient avec l'assiette (la réponse) et la pose devant le client.

```
  CLIENT                SERVEUR               CUISINE
 (navigateur)          (backend FastAPI)     (base PostgreSQL)
     │                       │                      │
     │  « Les repas ? »      │                      │
     │ ────────────────────► │                      │
     │                       │  « Donne les repas » │
     │                       │ ───────────────────► │
     │                       │  ◄─────────────────  │
     │                       │     (les données)    │
     │  ◄─────────────────── │                      │
     │   (la liste des repas)│                      │
```

> 💡 **Concept**
> Le client demande, le serveur répond. Le client ne touche jamais directement à la cuisine. C'est le serveur qui fait l'intermédiaire. C'est une question d'organisation **et de sécurité**.

#### Relié au projet

Dans CuisineEnsemble :
- Quand tu ouvres la page d'accueil, le **navigateur** (client) demande au **backend** (serveur) la liste des repas du quartier.
- Le backend va lire ces repas dans **PostgreSQL** (la cuisine).
- Puis il renvoie la liste au navigateur, qui l'affiche joliment.

> ✅ **À retenir**
> Client = qui demande. Serveur = qui répond. Base de données = où sont rangées les informations. Le client ne parle jamais directement à la base.

---

### 1.5 — Le protocole HTTP : la langue commune du web

Pour que le client et le serveur se comprennent, ils doivent parler la **même langue**. Cette langue s'appelle **HTTP** (HyperText Transfer Protocol).

Un **protocole**, c'est simplement un ensemble de règles de communication. Comme les règles de politesse au restaurant : on dit « bonjour », on commande, le serveur confirme, etc.

Chaque échange HTTP se fait en deux temps : une **requête** (le client demande) et une **réponse** (le serveur répond).

#### La requête (ce que le client envoie)

Une requête contient plusieurs éléments :

- **La méthode** : c'est le *verbe*, ce qu'on veut faire. Les quatre principales :
  - `GET` → **lire / récupérer** quelque chose (« montre-moi les repas »).
  - `POST` → **créer** quelque chose (« crée un nouveau repas »).
  - `PUT` → **modifier** quelque chose existant (« change la date de ce repas »).
  - `DELETE` → **supprimer** quelque chose (« annule ce repas »).
- **L'URL** : l'adresse de ce qu'on vise (ex : `/meals` pour la liste des repas).
- **Les en-têtes** (headers) : des informations en plus, comme « je suis connecté, voici ma carte d'identité » ou « je veux la réponse en JSON ».
- **Le corps** (body) : les données envoyées, surtout pour `POST` et `PUT` (ex : le titre et la date du nouveau repas).

> 💡 **Concept**
> Pense à un bon de commande au restaurant : la méthode = l'action (commander, modifier, annuler), l'URL = quel plat, les en-têtes = tes infos (allergies, table), le corps = les détails du plat souhaité.

#### La réponse (ce que le serveur renvoie)

Une réponse contient :

- **Un code de statut** : un nombre à 3 chiffres qui dit si tout s'est bien passé.
- **Des en-têtes** : des informations sur la réponse (type de contenu, etc.).
- **Un corps** : le contenu demandé (la liste des repas, par exemple), souvent en JSON.

#### Le tableau des codes de statut

Les codes de statut sont regroupés par familles :
- **2xx** = succès (tout va bien).
- **4xx** = erreur du **client** (tu as fait quelque chose de mal).
- **5xx** = erreur du **serveur** (le serveur a planté).

Voici les principaux, avec un exemple tiré de CuisineEnsemble :

| Code | Signification | Exemple dans le projet |
|------|---------------|------------------------|
| **200** | OK, succès | La liste des repas s'affiche correctement. |
| **201** | Créé | Un nouveau repas a bien été créé après un `POST /meals`. |
| **204** | Succès, sans contenu | Tu te désinscris d'un repas : c'est fait, rien à renvoyer. |
| **400** | Mauvaise requête | Tu envoies une date de repas mal formée. |
| **401** | Non authentifié | Tu essaies de t'inscrire à un repas **sans être connecté**. |
| **403** | Interdit | Tu es connecté, mais tu tentes de supprimer le repas **d'un autre** voisin. |
| **404** | Introuvable | Tu demandes `/meals/9999` mais ce repas **n'existe pas**. |
| **409** | Conflit | Tu essaies de t'inscrire à un repas où tu es **déjà inscrit**. |
| **422** | Données invalides | Il manque un champ obligatoire (ex : pas de titre pour le repas). |
| **500** | Erreur serveur | Un bug dans le backend l'a fait planter. |

> ⚠️ **Piège courant**
> On confond souvent **401** et **403**. **401** = « je ne sais pas qui tu es » (pas connecté). **403** = « je sais qui tu es, mais tu n'as pas le droit ». Au restaurant : 401 = tu n'as pas montré ta réservation ; 403 = tu as une réservation, mais tu veux entrer en cuisine, c'est interdit.

> ✅ **À retenir**
> Méthode = le verbe (GET/POST/PUT/DELETE). Code de statut = le résultat. 2xx ça marche, 4xx c'est ta faute, 5xx c'est la faute du serveur.

---

### 1.6 — Le cycle de vie complet d'une requête

Maintenant, assemblons tout. Que se passe-t-il, étape par étape, quand tu ouvres CuisineEnsemble pour voir les repas du quartier ?

1. **Tu tapes l'adresse** dans le navigateur (ou tu cliques sur un lien).
2. **Le navigateur demande au DNS** : « C'est quoi l'adresse IP de ce nom de domaine ? » Le DNS répond avec l'adresse IP.
3. **Le navigateur contacte le serveur** à cette adresse IP, sur le bon port, et envoie une **requête HTTP** (`GET /meals`).
4. **Le backend reçoit la requête.** Il comprend qu'on veut la liste des repas.
5. **Le backend interroge la base de données** PostgreSQL : « Donne-moi tous les repas. »
6. **La base répond** avec les données.
7. **Le backend prépare une réponse HTTP** (code 200, corps en JSON) et la renvoie au navigateur.
8. **Le navigateur reçoit la réponse** et **affiche** la page joliment.

```
 ┌───────────┐   1. tape l'adresse
 │   TOI     │
 └─────┬─────┘
       │ 2. « quelle IP ? »      ┌─────────┐
       ├────────────────────────►│   DNS   │
       │◄────────────────────────┤ (annuaire)
       │   IP = 142.x.x.x        └─────────┘
       │
       │ 3. GET /meals           ┌──────────────┐
       ├────────────────────────►│   BACKEND    │
       │                         │  (FastAPI)   │
       │                         └──────┬───────┘
       │                       5. SELECT │  ▲
       │                                 ▼  │ 6. données
       │                         ┌──────────────┐
       │                         │ BASE (Postgres)│
       │                         └──────────────┘
       │ 7. réponse 200 + JSON
       │◄────────────────────────────────
       │ 8. affiche les repas
       ▼
   [ Page web avec la liste des repas ]
```

> 💡 **Concept**
> Tout ce ballet se déroule en une fraction de seconde. À chaque clic, ce cycle complet recommence : demande → DNS → serveur → base → réponse → affichage.

> ✅ **À retenir**
> Une page web n'apparaît pas par magie. C'est le résultat d'un aller-retour : ton navigateur demande, le serveur va chercher en base, et renvoie le résultat.

---

### 1.7 — Le format JSON : comment les données voyagent

Quand le backend renvoie des repas au navigateur, dans quel format les envoie-t-il ? Le plus souvent en **JSON** (JavaScript Object Notation).

#### Définition simple

JSON est une façon d'**écrire des informations** que les humains *et* les machines comprennent. C'est du texte structuré, organisé en **paires clé / valeur**.

- Une **clé** = le nom de l'information (ex : `titre`).
- Une **valeur** = le contenu de l'information (ex : `"Lasagnes maison"`).

#### L'analogie de la fiche d'identité

Pense à une fiche remplie :

```
Nom    : Dupont
Prénom : Marie
Âge    : 34
```

JSON, c'est pareil, mais avec une syntaxe précise : des accolades `{ }`, des deux-points `:` entre la clé et la valeur, et des virgules entre les paires.

#### Exemple : un repas en JSON

```json
{
  "id": 3,
  "titre": "Lasagnes maison",
  "description": "Lasagnes végétariennes pour 6 personnes",
  "date": "2026-06-20T19:30:00",
  "places_disponibles": 4,
  "organisateur_id": 12,
  "quartier": "Belleville"
}
```

#### Exemple : un utilisateur en JSON

```json
{
  "id": 12,
  "nom": "Marie Dupont",
  "email": "marie@exemple.fr",
  "quartier": "Belleville",
  "repas_organises": 7
}
```

Remarque que les valeurs ont des **types** : du texte (entre guillemets), des nombres (sans guillemets), des vrai/faux (`true`/`false`). Et qu'on peut imbriquer : une liste de repas serait une suite d'objets entre crochets `[ ]`.

> ⚠️ **Piège courant**
> En JSON, le texte est **toujours entre guillemets doubles** `"..."`. Les nombres, eux, n'en ont pas. Écrire `"places": "4"` (avec guillemets) au lieu de `"places": 4` peut provoquer des erreurs côté serveur.

> ✅ **À retenir**
> JSON = le langage universel pour échanger des données sur le web. Des paires clé/valeur, lisibles par tous.

---

### 1.8 — Les API et le style REST

#### Qu'est-ce qu'une API ?

Une **API** (Application Programming Interface) est une **porte d'entrée** qu'un programme offre pour qu'on puisse lui parler. C'est l'ensemble des « commandes » qu'on a le droit d'envoyer au backend.

> 💡 **Concept**
> Analogie : le **menu** d'un restaurant. Le menu liste ce que tu peux commander. Tu ne vas pas en cuisine décider toi-même : tu choisis dans ce que le menu propose. L'API du backend CuisineEnsemble, c'est la liste des demandes autorisées.

#### Le style REST

**REST** est une façon très répandue d'organiser une API. L'idée centrale : on raisonne en **ressources**.

Une **ressource** est une « chose » que gère l'application : un repas, un utilisateur, une inscription. Chaque ressource a une **URL** qui ressemble à un **chemin**, comme dans un système de dossiers.

Regarde ces URL du projet :

- `/meals` → **toute la collection** des repas.
- `/meals/3` → **un repas précis**, celui qui a l'identifiant 3.
- `/meals/3/register` → l'action de **s'inscrire** au repas numéro 3.

#### Pourquoi une URL « ressemble à un chemin » ?

Parce qu'on organise les ressources de manière **hiérarchique**, comme des dossiers et sous-dossiers sur ton ordinateur. `/meals/3` se lit : « dans la collection des repas, prends l'élément 3 ». C'est logique et prévisible.

#### Les méthodes = les verbes

Le génie de REST : on combine une **URL** (le *quoi*) avec une **méthode HTTP** (le *verbe*, l'action). Tableau pour CuisineEnsemble :

| Méthode + URL | Ce que ça fait |
|---------------|----------------|
| `GET /meals` | Lister tous les repas |
| `GET /meals/3` | Voir le détail du repas 3 |
| `POST /meals` | Créer un nouveau repas |
| `PUT /meals/3` | Modifier le repas 3 |
| `DELETE /meals/3` | Supprimer le repas 3 |
| `POST /meals/3/register` | S'inscrire au repas 3 |

> 💡 **Concept**
> Même URL, mais selon le verbe, l'effet change. `GET /meals/3` lit le repas 3 ; `DELETE /meals/3` le supprime. Le nom (URL) désigne la chose, le verbe (méthode) dit quoi en faire.

> ✅ **À retenir**
> API = la liste des demandes autorisées. REST = organiser ces demandes autour de ressources (URL = chemins) et de verbes (méthodes HTTP).

---

### 1.9 — HTTPS et le chiffrement : pourquoi le « S » compte

Tu as sûrement remarqué le petit cadenas et le `https://` dans la barre d'adresse. Que signifie ce **S** ?

- **HTTP** = la communication circule **en clair**. N'importe qui sur le chemin pourrait la lire.
- **HTTPS** = la même chose, mais **chiffrée** (le S veut dire *Secure*).

#### L'analogie de l'enveloppe

Envoyer une requête en HTTP, c'est comme envoyer une **carte postale** : le facteur, et tous ceux qui la manipulent, peuvent lire le message. HTTPS, c'est mettre le message dans une **enveloppe scellée et codée** que seul le destinataire peut ouvrir.

#### Pourquoi c'est important

Sur CuisineEnsemble, on échange des informations sensibles : mots de passe, e-mails, identités des voisins. Sans HTTPS, un curieux mal intentionné sur le même réseau Wi-Fi pourrait intercepter le mot de passe de Marie au moment où elle se connecte. Avec HTTPS, même s'il intercepte les données, elles sont illisibles pour lui.

> ✅ **À retenir**
> HTTPS = HTTP + chiffrement. Indispensable dès qu'il y a des mots de passe ou des données personnelles. Aujourd'hui, c'est la norme pour tous les sites sérieux.

---

### 1.10 — WebSocket contre HTTP : le chat en temps réel

Dernier concept du module, et pas des moindres. CuisineEnsemble propose un **chat** où les voisins discutent en direct. Pour ça, HTTP classique ne suffit pas. On utilise **WebSocket**.

#### Le problème avec HTTP

HTTP fonctionne en **question-réponse** : le client demande, le serveur répond, puis la connexion se ferme. Pour la suivante, on recommence tout.

> 💡 **Concept**
> HTTP, c'est comme **s'écrire des lettres**. Tu envoies une lettre, tu attends la réponse, puis tu refermes la boîte aux lettres. Pour un chat, ce serait épuisant : il faudrait demander sans arrêt « Y a-t-il un nouveau message ? Et maintenant ? Et maintenant ? »

#### La solution : WebSocket

**WebSocket** ouvre un **canal permanent** entre le client et le serveur. Une fois la connexion établie, elle **reste ouverte**. Les deux côtés peuvent s'envoyer des messages **à tout moment**, sans tout recommencer.

> 💡 **Concept**
> WebSocket, c'est comme un **appel téléphonique** : la ligne reste ouverte, chacun parle quand il veut, l'autre entend immédiatement. Idéal pour un chat en direct.

#### Comparaison

```
   HTTP (lettres)                 WebSocket (téléphone)
   ─────────────                  ─────────────────────
   Client → demande               Client ↔ Serveur
   Serveur → réponse              (ligne ouverte en
   [connexion fermée]              permanence, dans
   ... on recommence ...          les deux sens)
```

| | HTTP | WebSocket |
|---|------|-----------|
| Modèle | Question / réponse | Canal permanent |
| Connexion | Ouverte puis fermée | Reste ouverte |
| Sens | Client demande, serveur répond | Les deux peuvent parler |
| Idéal pour | Charger une page, lister des repas | Chat, notifications en direct |

#### Relié au projet

Dans CuisineEnsemble :
- **Afficher la liste des repas** → HTTP (`GET /meals`). On demande une fois, on reçoit, terminé.
- **Le chat des voisins** → WebSocket. La connexion reste ouverte. Quand Marie envoie « Qui apporte le dessert ? », tous les participants connectés voient le message **instantanément**, sans rafraîchir la page.

> ⚠️ **Piège courant**
> WebSocket ne remplace pas HTTP. Les deux coexistent. On utilise HTTP pour la plupart des actions, et WebSocket **seulement** pour ce qui doit être en temps réel.

> ✅ **À retenir**
> HTTP = lettres (question-réponse ponctuelle). WebSocket = téléphone (canal ouvert en continu). Le chat temps réel de CuisineEnsemble repose sur WebSocket.

---

### ✅ Ce qu'il faut retenir

- **Programmer**, c'est écrire une recette d'étapes précises que l'ordinateur suit à la lettre.
- **Internet** = les routes (le réseau) ; **le Web** = un véhicule qui roule dessus (les sites et applications).
- Chaque machine a une **adresse IP** ; le **DNS** traduit les noms de domaine en adresses IP ; le **port** désigne un programme précis (5173 frontend, 8000 backend, 5432 base dans le projet).
- Le **navigateur** demande, reçoit et affiche les pages.
- Modèle **client / serveur** : le client (navigateur) demande, le serveur (backend) répond, la base de données stocke. Le client ne parle jamais directement à la base.
- **HTTP** est la langue commune : une **requête** (méthode, URL, en-têtes, corps) et une **réponse** (code de statut, en-têtes, corps). 2xx = succès, 4xx = erreur du client, 5xx = erreur du serveur.
- Le **cycle d'une requête** : navigateur → DNS → serveur → base → réponse → affichage.
- **JSON** = le format universel pour échanger des données (paires clé/valeur).
- Une **API** est la liste des demandes autorisées ; le style **REST** organise tout en ressources (URL = chemins) et verbes (méthodes).
- **HTTPS** chiffre les échanges : indispensable pour les mots de passe et données personnelles.
- **WebSocket** ouvre un canal permanent pour le temps réel (le chat), là où HTTP fonctionne en question-réponse ponctuelle.

---

### 📝 Exercices de révision

1. **Internet vs Web.** Avec tes propres mots, explique la différence entre « Internet » et « le Web ». Trouve une analogie différente de celle du cours (routes / voiture).

2. **Les ports.** Dans CuisineEnsemble, à quoi servent les ports 5173, 8000 et 5432 ? Que se passerait-il si le programme du port 8000 ne tournait pas, alors que le frontend (5173) est lancé ?

3. **Les codes de statut.** Pour chacune des situations suivantes, indique quel code HTTP tu attends : (a) un voisin tente de s'inscrire à un repas sans être connecté ; (b) il s'inscrit à un repas où il figure déjà ; (c) il demande un repas dont l'identifiant n'existe pas ; (d) la création d'un nouveau repas réussit.

4. **Le cycle d'une requête.** Remets dans le bon ordre les étapes suivantes : « le backend interroge la base », « le navigateur demande l'IP au DNS », « le navigateur affiche la page », « le serveur renvoie une réponse », « le navigateur envoie GET /meals ».

5. **HTTP ou WebSocket ?** Pour chacune de ces fonctionnalités de CuisineEnsemble, dis si tu utiliserais plutôt HTTP ou WebSocket, et explique pourquoi : (a) afficher la liste des repas du quartier ; (b) le chat en direct entre participants ; (c) créer un nouveau repas.


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

## Module 3 — JavaScript, JSON, HTML et CSS (pour lire le frontend)

Le « frontend » (la partie visible dans le navigateur) de **CuisineEnsemble** est construit avec React, qui repose sur quatre piliers : **JavaScript** (la logique), **HTML** (la structure), **CSS** (l'apparence) et **JSON** (l'échange de données). Ce module te donne les bases pour lire ce code. On part de zéro.

### Qu'est-ce que JavaScript ?

**JavaScript** (souvent abrégé « JS ») est le langage qui s'exécute dans le **navigateur web** (Chrome, Firefox...). C'est lui qui rend une page vivante : réagir à un clic, afficher une liste, envoyer un formulaire.

> 💡 **Concept**
> Si une page web était une voiture : le **HTML** est la carrosserie (la structure), le **CSS** est la peinture (l'apparence), et le **JavaScript** est le moteur (ce qui bouge et réagit).

### Les variables : const et let

En JavaScript moderne, on déclare une variable avec `const` ou `let`.

```javascript
const titre = "Couscous royal";  // ne changera pas
let places = 6;                  // pourra changer
places = 5;                      // autorisé avec let
```

- `const` (constante) : la valeur ne sera **pas réassignée**. À utiliser par défaut.
- `let` : la valeur **peut changer** plus tard.

> ⚠️ **Piège courant**
> Réassigner une `const` provoque une erreur. Utilise `const` quand la valeur est fixe, et `let` seulement quand tu dois la modifier.

### Les types

JavaScript a des types proches de Python :

- chaîne de caractères (texte) : `"bonjour"` ;
- nombre : `42`, `19.99` (pas de distinction entier/décimal) ;
- booléen : `true` ou `false` (en minuscules, contrairement à Python) ;
- `null` et `undefined` : l'absence de valeur.

### Les objets et les tableaux

Un **objet** regroupe des données par clés (comme un dictionnaire Python) :

```javascript
const meal = {
  id: 1,
  titre: "Couscous royal",
  places: 6
};
meal.titre;   // "Couscous royal" (on accède avec un point)
```

Un **tableau** (*array*) est une liste ordonnée, entre crochets :

```javascript
const meals = [meal1, meal2, meal3];
meals[0];   // premier élément (on compte à partir de 0)
```

> 💡 **Concept**
> Un objet est une **fiche** (chaque info a une étiquette) ; un tableau est une **liste numérotée**. On combine souvent les deux : un tableau d'objets, par exemple une liste de repas.

### Les fonctions classiques et fléchées

La forme classique :

```javascript
function additionner(a, b) {
  return a + b;
}
```

La forme **fléchée** (*arrow function*), plus courte et omniprésente en React :

```javascript
const additionner = (a, b) => a + b;
const f = (x) => x + 1;
```

La flèche `=>` se lit « donne ». `(x) => x + 1` veut dire « pour un x donné, renvoie x + 1 ». Quand le corps tient sur une ligne, le `return` est implicite.

> 💡 **Concept**
> Une fonction fléchée est juste une **écriture raccourcie** d'une fonction. `(x) => x + 1` et `function(x){ return x + 1; }` font exactement la même chose.

### Les méthodes de tableaux essentielles pour React

Ces quatre méthodes reviennent partout dans le frontend. Chacune prend une fonction en argument et l'applique aux éléments du tableau.

**`.map()`** — transforme chaque élément et renvoie un nouveau tableau de même taille. C'est LA méthode pour transformer une liste de données en liste d'éléments d'affichage :

```javascript
const titres = meals.map((m) => m.titre);
// transforme une liste de repas en liste de leurs titres
```

**`.filter()`** — garde seulement les éléments qui passent un test :

```javascript
const dispo = meals.filter((m) => m.places > 0);
// garde uniquement les repas où il reste de la place
```

**`.find()`** — renvoie le **premier** élément qui passe le test (ou `undefined`) :

```javascript
const repas = meals.find((m) => m.id === 3);
// trouve le repas dont l'id vaut 3
```

**`.some()`** — renvoie `true` si **au moins un** élément passe le test :

```javascript
const ilResteDeLaPlace = meals.some((m) => m.places > 0);
// vrai si au moins un repas a de la place
```

> 💡 **Concept**
> `.map` = transformer toute la liste, `.filter` = trier en gardant certains, `.find` = chercher un seul, `.some` = vérifier « est-ce qu'au moins un... ? ».

> ✅ **À retenir**
> `.map()` est la méthode reine en React : elle convertit une liste de données (repas) en une liste de petits affichages (cartes), comme tu le verras dans la section JSX.

### La déstructuration

La **déstructuration** permet d'extraire en une ligne plusieurs valeurs d'un objet ou d'un tableau.

Depuis un **objet** (on cite les clés) :

```javascript
const { user, login } = useAuth();
// équivaut à : const user = useAuth().user; const login = useAuth().login;
```

Depuis un **tableau** (on cite par position) :

```javascript
const [a, b] = useState(...);
// a = premier élément, b = deuxième élément
```

> 💡 **Concept**
> Déstructurer, c'est **vider un sac de courses en posant chaque article à sa place** d'un seul geste, plutôt qu'un par un.

### Le spread `...`

L'opérateur **spread** (`...`) « déverse » le contenu d'un objet (ou d'un tableau) dans un autre. Très utile pour **copier en modifiant**.

```javascript
const form = { titre: "Ancien", places: 6 };
const nouveau = { ...form, titre: "x" };
// nouveau = { titre: "x", places: 6 }
```

`...form` recopie toutes les clés de `form`, puis `titre: 'x'` écrase la valeur de `titre`.

> 💡 **Concept**
> Le spread, c'est **photocopier un document puis corriger une ligne** : tu gardes tout le reste à l'identique. En React, on l'utilise sans cesse pour mettre à jour un formulaire.

### Les promesses et async / await

Certaines opérations sont **longues** (appeler le serveur). Une **promesse** (*promise*) représente un résultat « à venir ». Pour l'attendre, on utilise `async` / `await`.

```javascript
async function chargerRepas() {
  const reponse = await api.get('/meals');
  return reponse.data;
}
```

`await api.get('/meals')` signifie : « envoie la requête au serveur, et attends sa réponse avant de continuer ». Le mot `async` est obligatoire sur la fonction qui contient un `await`.

> 💡 **Concept**
> Une promesse, c'est un **ticket de pressing** : on te le donne tout de suite, mais le vêtement (le résultat) n'est prêt que plus tard. `await` = attendre que le vêtement soit prêt.

### Les modules : import / export

Comme en Python, le code est réparti en fichiers. On **exporte** ce qu'on veut partager et on l'**importe** ailleurs.

```javascript
// dans api/client.js
export const api = ...;

// dans une page
import { api } from '../api/client';
```

> 💡 **Concept**
> `export` = mettre un outil sur l'étagère commune ; `import` = aller le chercher quand on en a besoin.

### Optional chaining `?.` et valeur par défaut `||`

Le **optional chaining** `?.` évite de planter quand une donnée est absente.

```javascript
user?.email
// si user existe, renvoie user.email ; sinon renvoie undefined (sans erreur)
```

Le `||` (« ou ») fournit une **valeur de repli** quand la valeur de gauche est vide :

```javascript
const nom = user?.nom || "Invité";
// si user.nom est absent, on affiche "Invité"
```

> ⚠️ **Piège courant**
> Sans `?.`, lire `user.email` quand `user` n'existe pas encore (par exemple pendant le chargement) fait planter la page. Le `?.` est ta ceinture de sécurité.

### JSON en détail

**JSON** (*JavaScript Object Notation*) est un **format texte d'échange de données**. Quand le frontend demande des repas au backend, celui-ci répond en JSON. C'est la langue commune entre les deux mondes.

```json
{
  "id": 1,
  "titre": "Couscous royal",
  "places": 6,
  "complet": false
}
```

Ses règles : des accolades pour les objets, des crochets pour les listes, les **clés toujours entre guillemets doubles**, et des valeurs de type texte, nombre, booléen, liste, objet ou `null`.

> 💡 **Concept**
> JSON est l'**enveloppe postale** des données : un format que le serveur (Python) et le navigateur (JavaScript) savent tous les deux lire et écrire. Remarque comme il ressemble à un objet JavaScript ou à un dictionnaire Python !

### HTML : l'essentiel

**HTML** décrit la **structure** d'une page avec des **balises** entre chevrons `< >`. La plupart vont par paire : une balise ouvrante et une fermante.

```html
<h1>Titre principal</h1>
<p>Un paragraphe de texte.</p>
<button>Cliquez ici</button>
```

Une balise peut porter des **attributs** (des réglages) :

```html
<a href="https://exemple.com">un lien</a>
```

Les **éléments de formulaire** servent à saisir des données :

```html
<form>
  <input type="text" placeholder="Votre nom" />
  <button type="submit">Envoyer</button>
</form>
```

- `<form>` regroupe un formulaire ;
- `<input>` est un champ de saisie ;
- `<button>` est un bouton.

> 💡 **Concept**
> Les balises HTML sont les **briques** d'une page : titres, paragraphes, boutons, champs. On les empile pour bâtir la structure, comme un jeu de construction.

Tu reverras ces balises presque à l'identique dans le JSX de React.

### CSS : l'essentiel

**CSS** gère l'**apparence** (couleurs, tailles, espacements). On choisit quoi styliser avec un **sélecteur**, puis on liste des propriétés.

```css
.btn {
  background-color: blue;
  color: white;
}
```

Ici `.btn` est un sélecteur de **classe** : il s'applique à tout élément portant la classe `btn`. En HTML, on relie un élément à une classe via l'attribut `class` (ou `className` en React).

Plutôt que tout écrire soi-même, on utilise souvent un **framework CSS** comme **Bootstrap**, qui fournit des classes toutes prêtes :

```html
<button class="btn btn-primary">Valider</button>
```

`btn` donne l'allure d'un bouton, `btn-primary` lui donne la couleur principale. Aucun CSS à écrire : on assemble des classes existantes.

> 💡 **Concept**
> Un framework CSS comme Bootstrap, c'est un **catalogue de meubles en kit** : au lieu de fabriquer chaque bouton à la main, tu choisis un modèle prêt à poser via ses classes.

### JSX : du HTML dans du JavaScript

**JSX** est la syntaxe de React. Elle permet d'écrire ce qui ressemble à du HTML **directement dans du JavaScript**. La nuance majeure : on peut y insérer des valeurs dynamiques en les plaçant entre **accolades** `{ }`.

```jsx
<h5>{meal.titre}</h5>
```

Ici, `{meal.titre}` n'est pas du texte fixe : React le remplace par la valeur réelle du titre du repas. Tout ce qui est entre `{ }` est une **expression JavaScript**.

On combine souvent JSX avec `.map()` pour transformer une liste de données en liste d'éléments à afficher :

```jsx
{meals.map((m) => <div key={m.id}>{m.titre}</div>)}
```

Lis-le ainsi : « pour chaque repas `m` de la liste `meals`, fabrique un `<div>` contenant son titre ». L'attribut `key={m.id}` donne à chaque élément un identifiant unique, ce dont React a besoin pour s'y retrouver.

> ⚠️ **Piège courant**
> En JSX, on écrit `className` au lieu de `class` (car `class` est un mot réservé de JavaScript), et `<input />` se ferme tout seul. N'oublie pas la `key` quand tu utilises `.map()`, sinon React affiche un avertissement.

> ✅ **À retenir**
> JSX = HTML + JavaScript. Le HTML donne la forme, les `{ }` injectent les données, et `.map()` répète un modèle pour chaque élément d'une liste. C'est le cœur de l'affichage en React.

### ✅ Ce qu'il faut retenir

- **JavaScript** est le langage du navigateur ; on déclare avec `const` (fixe) ou `let` (modifiable).
- Les **objets** (`{ }`) et **tableaux** (`[ ]`) structurent les données ; les méthodes `.map`, `.filter`, `.find`, `.some` les manipulent.
- Les **fonctions fléchées** (`(x) => x + 1`), la **déstructuration** (`const { user } = ...`) et le **spread** (`{ ...form }`) sont des raccourcis incontournables de React.
- `async`/`await` attend les opérations longues (comme `await api.get('/meals')`) ; `?.` et `||` protègent contre les valeurs absentes.
- **JSON** est le format d'échange entre backend et frontend ; il ressemble à un objet JS et à un dictionnaire Python.
- **HTML** structure, **CSS** (et Bootstrap via `className="btn btn-primary"`) habille, et **JSX** mélange HTML et JavaScript avec `{expression}`.

### 📝 Exercices de révision

1. Déclare un tableau `meals` de trois objets ayant chacun `id`, `titre` et `places`. Avec `.map()`, crée un tableau qui ne contient que les titres.
2. Utilise `.filter()` pour ne garder que les repas dont `places > 0`, puis `.some()` pour savoir s'il reste au moins une place quelque part.
3. À partir de `const form = { titre: "x", places: 6 }`, crée un nouvel objet identique mais avec `places` à `5`, en utilisant le spread.
4. Explique la différence entre `class` (HTML) et `className` (JSX), et pourquoi on a besoin de `key` dans un `.map()` JSX.
5. Écris un bout de JSX qui affiche `<li>{m.titre}</li>` pour chaque repas `m` d'une liste `meals`, en n'oubliant pas la `key`.


<div style="page-break-after: always;"></div>

# Partie II — Architecture & données



<div style="page-break-after: always;"></div>

## Module 4 — L'architecture du projet (vue d'ensemble)

Avant d'écrire la moindre ligne de code, il faut comprendre la **forme générale** de notre application CuisineEnsemble. C'est exactement comme quand on visite une maison : avant de poser le papier peint, on veut savoir où sont la cuisine, les chambres et la plomberie. Ce module est ce plan de la maison.

### Une application « full-stack », c'est quoi ?

Une application moderne n'est pas un seul gros programme. C'est plutôt une **équipe** de plusieurs programmes qui se parlent. On dit qu'une application est **full-stack** (« toute la pile ») quand on s'occupe à la fois de ce que voit l'utilisateur ET de ce qui se passe dans les coulisses.

> 💡 **Concept**
> *Full-stack* veut dire que le projet couvre **toute la chaîne** : l'écran de l'utilisateur, le cerveau qui traite les demandes, et la mémoire qui stocke les données.

**Analogie : le restaurant.** Imagine un restaurant.
- La **salle** avec les menus et les serveurs : c'est ce que voit le client.
- La **cuisine** où l'on prépare les plats selon les commandes : c'est le cerveau.
- Le **garde-manger** (le frigo, les réserves) où sont stockés les ingrédients : c'est la mémoire.

Le client ne va jamais directement dans le garde-manger : il passe sa commande au serveur, qui la transmet à la cuisine, qui va chercher les ingrédients. Notre application fonctionne **exactement** comme ça.

### L'architecture « 3 tiers »

On appelle cette organisation en trois parties l'**architecture 3 tiers** (« tiers » se prononce comme « tiair », cela veut dire « niveaux »). Les trois niveaux sont :

1. Le **frontend** (la salle du restaurant) = l'interface visible.
2. Le **backend** (la cuisine) = la logique et les règles.
3. La **base de données** (le garde-manger) = le stockage.

> 💡 **Concept**
> *Frontend* = « façade avant », ce qui est devant les yeux de l'utilisateur. *Backend* = « arrière-boutique », ce qui travaille derrière, invisible.

Voici le grand schéma de notre projet, avec les **protocoles** (la langue que chaque partie utilise pour parler) et les **ports** (la « porte numérotée » par laquelle on entre) :

```
   NAVIGATEUR DE L'UTILISATEUR
   ┌───────────────────────────────┐
   │        FRONTEND (React)        │   <- La "salle"
   │        port 5173               │      Ce qu'on voit et clique
   └───────────────┬───────────────┘
                   │
                   │  HTTP + JSON   (demandes/réponses classiques)
                   │  WebSocket     (chat en temps réel)
                   │
   ┌───────────────▼───────────────┐
   │        BACKEND (FastAPI)       │   <- La "cuisine"
   │        port 8000               │      Décide, vérifie, calcule
   └───────────────┬───────────────┘
                   │
                   │  SQL   (langage des bases de données)
                   │
   ┌───────────────▼───────────────┐
   │   BASE DE DONNÉES (PostgreSQL) │   <- Le "garde-manger"
   │   port 5432                    │      Range et retrouve les données
   └───────────────────────────────┘
```

**Le rôle de chaque brique :**

- **Le frontend** affiche les pages, les boutons, les formulaires. Il ne « sait » rien par lui-même : dès qu'il a besoin d'une information (la liste des repas, par exemple), il la **demande** au backend. Il parle en **HTTP+JSON** (des messages texte bien rangés) et, pour le chat instantané, en **WebSocket** (un fil de discussion qui reste ouvert).

- **Le backend** est le **cerveau**. Il reçoit les demandes du frontend, vérifie qui a le droit de faire quoi (es-tu connecté ?), applique les règles (une note doit être entre 1 et 5), puis va chercher ou ranger les données dans la base. Il répond ensuite au frontend.

- **La base de données** ne fait que **stocker** et **retrouver** les informations de manière fiable et organisée. Elle parle **SQL**. Elle ne décide de rien : elle obéit au backend.

> ⚠️ **Piège courant**
> Le frontend ne parle **jamais directement** à la base de données. Tout passe par le backend. C'est une règle de sécurité fondamentale : sinon, n'importe qui pourrait fouiller dans le garde-manger.

### Pourquoi séparer frontend et backend ?

On pourrait se demander : pourquoi se compliquer la vie avec trois programmes au lieu d'un seul ? Parce que la séparation apporte d'énormes avantages.

- **Spécialisation.** Chaque partie fait une seule chose, bien. Le frontend se concentre sur le beau et le pratique ; le backend sur les règles et la sécurité.
- **Sécurité.** Les secrets (mots de passe, calculs sensibles) restent côté backend, jamais exposés à l'utilisateur.
- **Réutilisation.** Un même backend pourrait nourrir un site web *et* une application mobile, sans rien changer.
- **Travail en équipe.** Une personne peut améliorer la salle pendant qu'une autre réorganise la cuisine.

> 💡 **Concept**
> On appelle ça la **séparation des responsabilités** : chaque morceau a un rôle clair et ne marche pas sur les pieds des autres.

### Le tour du dépôt

Maintenant, ouvrons la maison et visitons chaque pièce. Voici l'arborescence réelle du projet, commentée :

```
cuisine/
├── docker-compose.yml     # Lance base + backend + frontend ensemble
├── .env                   # Secrets et réglages
├── backend/
│   ├── app/
│   │   ├── main.py        # Point d'entrée de l'API
│   │   ├── config.py      # Lecture des réglages (variables d'env)
│   │   ├── database.py    # Connexion PostgreSQL (engine, session, Base)
│   │   ├── security.py    # Mots de passe (bcrypt) + jetons JWT
│   │   ├── dependencies.py# get_current_user (protection des routes)
│   │   ├── participants.py# is_participant (qui participe à un repas)
│   │   ├── models/        # Les tables (User, Meal, Registration, Message, Rating)
│   │   ├── schemas/       # Formes des données échangées + validation (Pydantic)
│   │   └── routers/       # Routes: auth, meals, chat, ratings, users
│   ├── alembic/           # Migrations (historique de la structure de la base)
│   ├── tests/             # Tests automatisés (pytest)
│   └── seed.py            # Données de démonstration
└── frontend/
    └── src/
        ├── main.jsx       # Point d'entrée du frontend
        ├── App.jsx        # Pages et routes
        ├── api/client.js  # Outil d'appel à l'API (axios + jeton)
        ├── context/       # AuthContext (état de connexion partagé)
        ├── pages/         # Login, Register, MealList, MealDetail, MealCreate, MapPage, UserProfile
        └── components/    # NavBar, Chat, RatingSection, ReputationBadge, LocationPicker, ProtectedRoute
```

**À la racine.** Le fichier `docker-compose.yml` est le **chef d'orchestre** : il sait démarrer les trois briques d'un coup. Le fichier `.env` contient les **secrets et réglages** (mots de passe, clés), séparés du code pour ne jamais les divulguer.

**Dans `backend/app/`** se trouve le cerveau :
- `main.py` est le **point d'entrée** : c'est par lui que l'API démarre.
- `config.py` **lit les réglages** rangés dans `.env`.
- `database.py` établit la **connexion à PostgreSQL** (l'« engine », les sessions, la « Base »).
- `security.py` s'occupe des **mots de passe** (chiffrés avec bcrypt) et des **jetons JWT** (la carte d'accès du visiteur).
- `dependencies.py` contient `get_current_user`, qui **protège les routes** (vérifie qu'on est bien connecté).
- `participants.py` contient `is_participant`, qui dit **qui participe à un repas**.
- `models/` décrit **les tables** de la base (User, Meal, Registration, Message, Rating).
- `schemas/` définit **la forme des données** échangées et les **valide** (avec Pydantic).
- `routers/` regroupe **les routes** par thème : auth, meals, chat, ratings, users.

Toujours dans `backend/` : `alembic/` garde **l'historique de la structure** de la base (les migrations), `tests/` contient les **tests automatisés** (pytest), et `seed.py` remplit la base de **données de démonstration**.

**Dans `frontend/src/`** se trouve la salle :
- `main.jsx` est le **point d'entrée** du frontend.
- `App.jsx` gère **les pages et la navigation**.
- `api/client.js` est l'**outil qui appelle l'API** (avec axios, en joignant le jeton).
- `context/` contient `AuthContext`, l'**état de connexion partagé** par toutes les pages.
- `pages/` regroupe les **écrans complets** (Login, Register, MealList, etc.).
- `components/` regroupe les **morceaux réutilisables** (NavBar, Chat, ratings, carte…).

> ✅ **À retenir**
> `backend/` = le cerveau (Python). `frontend/` = ce qu'on voit (JavaScript/React). `docker-compose.yml` lance tout. `.env` cache les secrets.

### Le flux global d'une action utilisateur

Suivons une action concrète, de bout en bout. Imaginons qu'une utilisatrice clique sur « Voir les repas » :

```
1. Clic dans le FRONTEND (page MealList)
        │
        ▼
2. api/client.js envoie une demande HTTP au BACKEND (port 8000)
        │  (avec le jeton JWT pour prouver l'identité)
        ▼
3. Le BACKEND (router meals) vérifie le jeton via dependencies.py
        │
        ▼
4. Le BACKEND demande les repas à la BASE en SQL (port 5432)
        │
        ▼
5. La BASE renvoie les lignes ; le BACKEND les met en forme (schemas)
        │
        ▼
6. Le BACKEND répond en JSON au FRONTEND
        │
        ▼
7. Le FRONTEND affiche joliment la liste à l'écran
```

Chaque brique a fait sa part, et **uniquement** sa part. C'est cette discipline qui rend l'application solide et facile à faire évoluer.

> 📝 **Exercice**
> Sur une feuille, redessine le schéma des 3 tiers de mémoire, en plaçant les bons ports (5173, 8000, 5432) et les bons protocoles (HTTP+JSON, WebSocket, SQL).

### La « stack » technique

La **stack** (« la pile ») est la liste des outils choisis pour construire le projet. Voici la nôtre :

- **React + Vite** : pour le frontend (React construit l'interface, Vite la fait démarrer vite).
- **FastAPI** : pour le backend (un cadre Python rapide pour créer des API).
- **PostgreSQL + SQLAlchemy + Alembic** : pour les données (PostgreSQL stocke, SQLAlchemy permet d'y parler depuis Python, Alembic gère les changements de structure).
- **Leaflet** : pour afficher les cartes (localiser les repas).
- **Docker** : pour emballer et lancer le tout proprement, partout pareil.

> ⚠️ **Piège courant**
> On confond souvent « le langage » et « l'outil ». Python est le langage du backend ; FastAPI est l'outil construit par-dessus. De même, JavaScript est le langage du frontend ; React est l'outil.

### ✅ Ce qu'il faut retenir

- Une application **full-stack** couvre toute la chaîne : interface, logique, stockage.
- L'**architecture 3 tiers** = frontend (port 5173) + backend (port 8000) + base de données (port 5432).
- Les protocoles : **HTTP+JSON** et **WebSocket** entre frontend et backend, **SQL** entre backend et base.
- Le frontend **ne parle jamais directement** à la base : tout passe par le backend.
- On sépare les briques pour la **spécialisation**, la **sécurité**, la **réutilisation** et le **travail en équipe**.
- `backend/` est le cerveau en Python ; `frontend/` est la salle en React ; `docker-compose.yml` lance tout ; `.env` protège les secrets.
- La stack : **React+Vite, FastAPI, PostgreSQL+SQLAlchemy+Alembic, Leaflet, Docker**.

### 📝 Exercices de révision

1. Avec l'analogie du restaurant, dis quelle partie (salle, cuisine, garde-manger) correspond au frontend, au backend et à la base de données.
2. Cite les trois ports du projet et associe chacun à sa brique.
3. Explique en une phrase pourquoi le frontend ne doit pas accéder directement à la base de données.
4. Dans l'arborescence, où se trouve le fichier qui gère les mots de passe et les jetons ? Et celui qui lance les trois briques d'un coup ?
5. Remets dans l'ordre les étapes du flux quand un utilisateur demande la liste des repas (frontend → backend → base → retour).
6. Pour chaque outil de la stack (React+Vite, FastAPI, PostgreSQL, Leaflet, Docker), dis en quelques mots à quoi il sert.


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

# Partie III — Le backend (le « cerveau »)



<div style="page-break-after: always;"></div>

## Module 7 — Les fondations du backend : configuration et connexion

Maintenant que tu sais décrire des tables avec des modèles (Module 6), il faut **brancher** ton application Python sur la vraie base de données PostgreSQL, et le faire **proprement**. Ce module pose deux fondations : la **configuration** (où sont rangés les réglages et les secrets) et la **connexion** (comment dialoguer avec la base). Ce sont les fondations sur lesquelles tout le reste de "CuisineEnsemble" s'appuie.

### Aucun secret en dur dans le code

Une application a besoin d'informations sensibles : le mot de passe de la base de données, une clé secrète pour signer les jetons de connexion, etc. La règle d'or est simple :

> ⚠️ **Piège courant**
> On n'écrit **jamais** un secret directement dans le code (on dit "en dur"). Le code part souvent sur GitHub, est lu par plusieurs personnes, et change selon l'environnement (ton ordinateur, le serveur de production…). Un mot de passe écrit dans le code, c'est comme coller le code de ta carte bancaire sur ta carte.

La solution : on range les secrets et les réglages **à l'extérieur** du code, dans des **variables d'environnement**, regroupées dans un fichier nommé `.env`.

> 💡 **Concept**
> Une **variable d'environnement** est une valeur fournie à l'application par son environnement (le système, ou un fichier `.env`), et non écrite dans le code. Le fichier `.env` ressemble à ceci :
> ```
> POSTGRES_USER=cuisine
> POSTGRES_PASSWORD=motdepassesecret
> JWT_SECRET_KEY=uneclesecrete
> ```
> Ce fichier n'est **pas** envoyé sur GitHub (on l'ajoute au `.gitignore`). Chaque environnement a son propre `.env`.

**Analogie.** Le code est la recette de cuisine que l'on peut partager publiquement. Le `.env`, c'est ton trousseau de clés personnel : la recette dit "ouvre le placard", mais la clé du placard reste chez toi.

### `pydantic-settings` : lire la configuration proprement

Lire un fichier `.env` à la main serait pénible et risqué (oublis, fautes de frappe, mauvais types). On utilise la bibliothèque **`pydantic-settings`**, qui lit automatiquement les variables d'environnement, **vérifie leur type**, applique des valeurs par défaut et signale ce qui manque.

> 💡 **Concept**
> `pydantic-settings` transforme un fichier `.env` en un objet Python sûr : chaque réglage devient un attribut, avec son type garanti. Si une variable obligatoire manque, l'application refuse de démarrer avec un message clair, plutôt que de planter plus tard de façon mystérieuse.

### Le fichier `config.py` ligne par ligne

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
```

- `class Settings(BaseSettings):` crée une classe `Settings` qui hérite de `BaseSettings` (fournie par `pydantic-settings`). Cet héritage lui donne le pouvoir de lire automatiquement les variables d'environnement.
- `model_config = SettingsConfigDict(...)` configure ce comportement :
  - `env_file=".env"` : "lis le fichier `.env`".
  - `extra="ignore"` : "si le `.env` contient des variables que je ne connais pas, ignore-les" (au lieu de provoquer une erreur).

```python
    postgres_user: str
    postgres_password: str
    postgres_db: str
```

- Trois réglages **sans valeur par défaut**. `: str` indique qu'on attend un **texte**. Comme il n'y a pas de `= ...`, ils sont **obligatoires** : l'application ne démarrera pas s'ils manquent dans le `.env`.
- Astuce de correspondance : l'attribut `postgres_user` lit automatiquement la variable `POSTGRES_USER` (majuscules). `pydantic-settings` fait la conversion tout seul.

```python
    postgres_host: str = "db"
    postgres_port: int = 5432
```

- Ici, il y a une **valeur par défaut** (`= "db"` et `= 5432`). Si la variable n'est pas dans le `.env`, c'est cette valeur qui est utilisée.
- `postgres_port: int` attend un **entier**. `pydantic-settings` convertit et vérifie le type automatiquement.

> 💡 **Concept**
> **Pourquoi des valeurs par défaut ?** Pour les réglages qui sont presque toujours les mêmes. Avec Docker, la base est souvent accessible à l'adresse `db` sur le port `5432`. Mettre une valeur par défaut évite de devoir tout réécrire dans chaque `.env`, tout en gardant la possibilité de la changer si besoin. À l'inverse, un mot de passe n'a **pas** de défaut : il doit être fourni explicitement.

```python
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
```

- `jwt_secret_key: str` : la clé secrète pour signer les jetons d'authentification. Obligatoire, et évidemment jamais en dur.
- `jwt_algorithm: str = "HS256"` : l'algorithme de signature, avec une valeur par défaut standard.
- `access_token_expire_minutes: int = 60` : durée de validité d'un jeton, 60 minutes par défaut.

```python
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
```

- `cors_origins` liste les adresses du site web autorisées à contacter ce backend (le CORS sera vu plus tard). C'est un **seul texte** contenant plusieurs adresses séparées par des virgules.

```python
    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]
```

- `@property` est un **décorateur** : il transforme une méthode en attribut "calculé". On l'utilisera sans parenthèses : `settings.cors_origins_list`, comme si c'était une simple variable, mais sa valeur est calculée à la volée.
- `self.cors_origins.split(",")` découpe le texte en une liste, en coupant à chaque virgule.
- `o.strip()` enlève les espaces autour de chaque adresse.
- `if o.strip()` ignore les morceaux vides (par exemple une virgule en trop).
- Résultat : une vraie **liste** Python d'adresses propres, à partir du texte unique.

> 💡 **Concept**
> Un `@property` sert à **dériver** une valeur à partir d'autres. Ici, on stocke les adresses sous forme de texte (pratique dans un `.env`), mais le reste du code a besoin d'une liste. Le `@property` fait la conversion automatiquement, sans dupliquer l'information.

```python
    @property
    def database_url(self) -> str:
        return (f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
                f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}")
```

- Encore un `@property`. Il construit l'**URL de connexion** complète à la base, à partir des réglages individuels.
- Les `f"..."` sont des **f-strings** : tout ce qui est entre `{...}` est remplacé par la valeur de l'attribut.
- Décortiquons l'URL produite, par exemple `postgresql+psycopg2://cuisine:motdepasse@db:5432/cuisinedb` :
  - `postgresql+psycopg2` : le type de base (`postgresql`) et le pilote Python utilisé pour lui parler (`psycopg2`).
  - `cuisine:motdepasse` : l'utilisateur et son mot de passe.
  - `@db:5432` : l'adresse du serveur (`db`) et son port (`5432`).
  - `/cuisinedb` : le nom de la base de données à utiliser.

> ✅ **À retenir**
> L'URL de connexion est **assemblée** à partir des réglages plutôt qu'écrite à la main. Si tu changes de mot de passe dans le `.env`, l'URL se met à jour toute seule. Une seule source de vérité, zéro répétition.

```python
settings = Settings()
```

- Cette ligne **crée l'objet** `Settings`. À ce moment précis, `pydantic-settings` lit le `.env`, vérifie les types, applique les défauts et signale les manques.
- `settings` est une **instance unique** que l'on importe partout dans le projet (`from app.config import settings`). Ainsi, tout le code lit la même configuration, chargée une seule fois.

> 💡 **Concept**
> Créer l'objet une seule fois, puis l'importer partout, s'appelle un **singleton**. Avantage : la configuration est lue une fois pour toutes au démarrage, et reste cohérente dans toute l'application.

### Le fichier `database.py` ligne par ligne

Ce fichier crée la connexion réelle à la base et les outils pour l'utiliser.

```python
engine = create_engine(settings.database_url, pool_pre_ping=True)
```

- `create_engine(...)` crée l'**engine** (le "moteur") : l'objet central qui sait se connecter à PostgreSQL. Il utilise l'URL calculée par notre `@property` (`settings.database_url`).
- `pool_pre_ping=True` : l'engine garde un **pool** (une réserve) de connexions prêtes à l'emploi. Avant de réutiliser une connexion, il envoie un petit "ping" pour vérifier qu'elle est toujours vivante. Si elle est morte (le serveur a coupé une connexion inactive), il en ouvre une neuve.

> 💡 **Concept**
> L'**engine** est comme le standard téléphonique de l'entreprise : il gère un ensemble de lignes téléphoniques (le pool de connexions) vers la base. `pool_pre_ping=True`, c'est vérifier la tonalité avant de parler, pour éviter de tomber sur une ligne coupée.

```python
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

- `sessionmaker(...)` crée une **fabrique de sessions** : un objet dont le seul rôle est de produire des sessions à la demande. On l'appelle `SessionLocal`.
- `bind=engine` rattache cette fabrique à notre engine : les sessions qu'elle produit utiliseront ce moteur de connexion.
- `autocommit=False` : les modifications ne sont **pas** enregistrées automatiquement. On décide nous-mêmes du bon moment avec `db.commit()`. C'est plus sûr.
- `autoflush=False` : SQLAlchemy n'envoie pas les changements en attente à la base à n'importe quel moment ; on garde le contrôle.

> 💡 **Concept**
> Une **session** est une **conversation** avec la base de données. Tu y poses tes questions (lectures) et tu y déposes tes changements (créations, modifications). Tant que tu n'as pas fait `commit()`, rien n'est définitivement enregistré : tu peux tout annuler. Une session sert le temps d'une opération, puis se ferme.

```python
Base = declarative_base()
```

- `declarative_base()` crée la classe **`Base`** : la fameuse classe parente dont héritent **tous** les modèles du Module 6 (`class User(Base)`, `class Meal(Base)`…). C'est elle qui relie les modèles à l'engine et permet de générer les tables.

> ✅ **À retenir**
> Voici la chaîne complète : `settings` fournit l'URL → `engine` se connecte avec cette URL → `SessionLocal` fabrique des sessions branchées sur l'engine → `Base` est le parent des modèles qui décrivent les tables. Tout part de la configuration.

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

Cette petite fonction est l'un des éléments les plus importants du backend. Décortiquons-la.

- `db = SessionLocal()` : on **ouvre** une nouvelle session (une nouvelle conversation avec la base).
- `try: ... finally: ...` : un bloc de sécurité. Le code du `try` s'exécute, et **quoi qu'il arrive** (succès **ou** erreur), le bloc `finally` s'exécutera toujours.
- `yield db` : `yield` "prête" la session au code qui en a besoin, puis **met la fonction en pause** ici. Le code appelant utilise la session, et quand il a fini, la fonction reprend juste après le `yield`.
- `db.close()` (dans le `finally`) : on **ferme** la session, libérant la connexion pour la rendre au pool. Grâce au `finally`, la session est fermée même si une erreur survient pendant son utilisation.

> 💡 **Concept**
> `get_db` suit un **pattern d'ouverture/fermeture garantie** : "ouvre la ressource, prête-la, puis ferme-la toujours". C'est exactement le rôle du couple `yield` / `finally`. On ne risque jamais de laisser une session ouverte et d'épuiser le pool de connexions.

> ⚠️ **Piège courant**
> Oublier de fermer une session est une erreur fréquente : les connexions s'accumulent, le pool se vide, et l'application finit par ne plus pouvoir parler à la base. Le `finally: db.close()` rend cet oubli impossible.

**Comment cette fonction est-elle utilisée ?** Avec FastAPI, on l'**injecte** dans les routes grâce à `Depends(get_db)`. Cela ressemble à ceci (aperçu) :

```python
def lire_repas(db = Depends(get_db)):
    ...
```

- `Depends(get_db)` dit à FastAPI : "avant d'exécuter cette route, appelle `get_db`, récupère la session qu'elle prête (`yield db`), et donne-la-moi dans la variable `db`". À la fin de la route, FastAPI reprend `get_db` après le `yield` et déclenche le `db.close()`.

> 💡 **Concept**
> Ce mécanisme s'appelle l'**injection de dépendances** : tu **déclares** ce dont tu as besoin (une session de base) et le framework te le **fournit** automatiquement, puis nettoie après usage. Tu n'ouvres ni ne fermes la session toi-même. Nous approfondirons ce concept dans un module dédié ; pour l'instant, retiens l'idée générale.

> 📝 **Exercice**
> Dans `get_db`, identifie : (1) la ligne qui ouvre la session, (2) la ligne qui la prête, (3) la ligne qui la ferme. Explique en une phrase pourquoi le `db.close()` est placé dans le `finally` et non juste après le `yield`.

### ✅ Ce qu'il faut retenir

- **Aucun secret en dur** : les mots de passe et clés vivent dans le fichier `.env` (jamais sur GitHub), sous forme de **variables d'environnement**.
- **`pydantic-settings`** lit le `.env`, vérifie les types, applique les valeurs par défaut et signale ce qui manque.
- Dans `Settings` : pas de défaut = réglage **obligatoire** ; un défaut = réglage **facultatif** avec valeur de secours.
- Un **`@property`** calcule une valeur dérivée (la liste CORS, l'URL de la base) sans la dupliquer.
- `settings = Settings()` crée une **instance unique** importée partout (singleton), chargée une fois au démarrage.
- L'**engine** gère la connexion et un pool ; `pool_pre_ping=True` vérifie qu'une connexion est vivante avant de la réutiliser.
- Une **session** est une conversation avec la base ; `SessionLocal` la fabrique ; `Base` est le parent des modèles.
- `get_db` ouvre la session, la prête avec `yield`, et la ferme **toujours** dans `finally` ; FastAPI l'utilise via `Depends(get_db)` (injection de dépendances).

### 📝 Exercices de révision

1. Pourquoi ne met-on jamais un mot de passe directement dans le code ? Où le range-t-on à la place ?
2. Dans `Settings`, quelle est la différence entre `postgres_password: str` et `postgres_host: str = "db"` ? Lequel est obligatoire ?
3. Explique le rôle du `@property` `database_url`. Que se passe-t-il pour l'URL si l'on change `postgres_password` dans le `.env` ?
4. À quoi sert `pool_pre_ping=True` dans `create_engine` ? Donne l'analogie du téléphone.
5. Qu'est-ce qu'une "session" en SQLAlchemy, et que se passe-t-il tant qu'on n'a pas appelé `commit()` ?
6. Dans `get_db`, pourquoi place-t-on `db.close()` dans le bloc `finally` ? Que risquerait-on en l'oubliant ?
7. Avec tes propres mots, qu'est-ce que l'injection de dépendances `Depends(get_db)` apporte à une route FastAPI ?


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

## Module 11 — Le temps réel : WebSocket et le chat de groupe

Jusqu'ici, notre application a fonctionné sur un principe simple : le navigateur **pose une question** (une requête HTTP) et le serveur **répond** une fois. C'est parfait pour s'inscrire, lister des repas ou noter un plat. Mais imagine maintenant le chat d'un repas « CuisineEnsemble » : Alice écrit « J'apporte le dessert ! » et Bob, déjà connecté, doit voir ce message **apparaître tout seul**, sans recharger sa page. Le modèle question-réponse de HTTP ne sait pas faire ça. C'est tout l'objet de ce module.

### La limite de HTTP

> 💡 **Concept**
> **HTTP** est un protocole « à sens unique et ponctuel » : le client parle, le serveur répond, puis la connexion se ferme. Le serveur ne peut **jamais** prendre l'initiative de parler au client.

**Analogie.** HTTP, c'est comme envoyer une lettre par la poste. Tu poses une question dans l'enveloppe, tu reçois une réponse quelques jours plus tard, puis le facteur repart. Si tu veux des nouvelles, tu dois renvoyer une lettre. Le facteur ne sonnera jamais spontanément à ta porte pour te dire « tiens, un nouveau message vient d'arriver ».

**Pourquoi c'est un problème pour le chat.** Pour un chat, on voudrait que le serveur **pousse** les nouveaux messages vers tous les participants dès qu'ils arrivent. Avec HTTP, la seule solution serait que chaque navigateur redemande « y a-t-il du nouveau ? » toutes les deux secondes (on appelle ça le *polling*). C'est lourd, lent, et ça gaspille des ressources.

### La solution : WebSocket

> 💡 **Concept**
> Un **WebSocket** est un **canal permanent et bidirectionnel** entre le navigateur et le serveur. Une fois ouvert, il reste ouvert : les deux côtés peuvent s'envoyer des messages **à tout moment**, dans les deux sens.

**Analogie.** Si HTTP est une lettre, le WebSocket est un **appel téléphonique**. Une fois la ligne établie, vous parlez tous les deux librement, aussi longtemps que vous voulez, sans raccrocher entre chaque phrase.

#### Le handshake (la poignée de main)

Un WebSocket ne tombe pas du ciel : il **commence** par une requête HTTP normale qui demande poliment « est-ce qu'on peut transformer cette connexion en canal permanent ? ». Si le serveur accepte, la connexion HTTP est « promue » en WebSocket. C'est le **handshake** : la poignée de main de départ qui ouvre la ligne téléphonique.

#### Les salles (une par repas)

Chaque repas a son propre chat. On ne veut pas qu'un message du repas n°7 arrive chez les participants du repas n°12. On organise donc les connexions en **salles** (*rooms*) : une salle par repas, identifiée par `meal_id`.

#### La diffusion (broadcast)

Quand un message arrive dans une salle, le serveur le **rediffuse à tous** les participants connectés de cette salle. C'est le **broadcast** : un seul message reçu, plusieurs envois.

#### La persistance

Le canal téléphonique ne garde aucune trace. Si Carla se connecte une heure plus tard, elle veut quand même lire ce qui s'est dit avant. On **enregistre** donc chaque message en base de données. À l'ouverture du chat, le navigateur récupère d'abord l'historique via une requête HTTP classique.

### L'historique des messages (HTTP classique)

Avant même d'ouvrir le WebSocket, on charge les anciens messages. C'est une route HTTP normale.

```python
@router.get("/meals/{meal_id}/messages", response_model=list[MessageRead])
def get_history(meal_id, db=Depends(get_db), current_user=Depends(get_current_user)):
    meal = db.get(Meal, meal_id)                      # on cherche le repas
    if meal is None: raise HTTPException(404, "Repas introuvable")
    if not is_participant(db, meal, current_user.id): # vérification de sécurité
        raise HTTPException(403, "Réservé aux participants")
    # on renvoie tous les messages du repas, triés par date croissante
    return db.query(Message).filter(Message.repas_id == meal_id).order_by(Message.horodatage).all()
```

On vérifie d'abord que le repas existe (sinon `404`), puis que l'utilisateur en est bien **participant** (sinon `403`). Pas question de lire les conversations d'un repas auquel on n'est pas inscrit. On renvoie ensuite les messages triés par `horodatage`, du plus ancien au plus récent.

### Le gestionnaire de connexions

```python
class ConnectionManager:
    def __init__(self): self.rooms: dict[int, list[WebSocket]] = {}
    async def connect(self, meal_id, websocket): self.rooms.setdefault(meal_id, []).append(websocket)
    def disconnect(self, meal_id, websocket): ...  # retire la connexion, supprime la salle si vide
    async def broadcast(self, meal_id, message):
        for websocket in list(self.rooms.get(meal_id, [])): await websocket.send_json(message)
manager = ConnectionManager()
```

`rooms` est un **dictionnaire** : la clé est l'`meal_id`, la valeur est la **liste des connexions ouvertes** dans cette salle.

- `connect` ajoute une connexion à la salle. `setdefault(meal_id, [])` veut dire : « s'il n'y a pas encore de salle pour ce repas, crée-en une vide, puis ajoute la connexion ».
- `disconnect` retire une connexion quand quelqu'un part, et supprime la salle si elle est devenue vide (ménage).
- `broadcast` parcourt **toutes** les connexions de la salle et envoie le message à chacune. C'est le cœur de la diffusion.

> ⚠️ **Piège courant**
> Dans `broadcast`, on écrit `list(self.rooms.get(meal_id, []))` : on fait une **copie** de la liste avant de la parcourir. Pourquoi ? Parce qu'une connexion peut se fermer pendant l'envoi, ce qui modifierait la liste en plein parcours. Parcourir une liste qu'on modifie en même temps provoque des bugs.

### Le jeton JWT passé dans l'URL

Pour les routes HTTP, on envoie le jeton dans l'en-tête `Authorization: Bearer ...`. Mais le WebSocket du navigateur a une **limitation technique** : il **n'autorise pas** d'ajouter cet en-tête à l'ouverture.

> ⚠️ **Piège courant**
> On ne peut pas mettre le jeton dans `Authorization` pour un WebSocket côté navigateur. On le passe donc en **paramètre d'URL** : `?token=...`. C'est la solution standard, mais ça veut dire qu'il faut utiliser **HTTPS/WSS** en production pour que l'URL (et donc le jeton) soit chiffrée sur le réseau.

### La route WebSocket : les 4 étapes

```python
@router.websocket("/ws/meals/{meal_id}/chat")
async def chat(websocket, meal_id, token: str = ""):
    db = SessionLocal()
    try:
        user = None
        try:
            payload = decode_access_token(token)        # on lit le jeton de l'URL
            sub = payload.get("sub")
            if sub is not None: user = db.get(User, int(sub))
        except jwt.PyJWTError: user = None              # jeton invalide => pas d'utilisateur
        meal = db.get(Meal, meal_id)
        # ÉTAPE 1 : authentifier AVANT d'accepter
        if user is None or meal is None or not is_participant(db, meal, user.id):
            await websocket.close(code=4403); return    # on refuse poliment
        user_id, user_nom = user.id, user.nom
    finally: db.close()
    # ÉTAPE 2 : accepter + rejoindre la salle
    await websocket.accept()
    await manager.connect(meal_id, websocket)
    try:
        # ÉTAPE 3 : boucle de réception + persistance
        while True:
            data = await websocket.receive_json()
            contenu = (data or {}).get("contenu", "").strip()
            if not contenu: continue                    # on ignore les messages vides
            db = SessionLocal()
            try:
                message = Message(contenu=contenu, auteur_id=user_id, repas_id=meal_id)
                db.add(message); db.commit(); db.refresh(message)
                charge = {"id": message.id, "contenu": message.contenu,
                          "horodatage": message.horodatage.isoformat(),
                          "auteur": {"id": user_id, "nom": user_nom}}
            finally: db.close()
            # ÉTAPE 4 : diffuser à toute la salle
            await manager.broadcast(meal_id, charge)
    except WebSocketDisconnect:
        manager.disconnect(meal_id, websocket)          # le client est parti
```

**Étape 1 — authentifier avant d'accepter.** On décode le jeton, on retrouve l'utilisateur, on vérifie le repas et la participation. Tout ça **avant** `accept()`. Si quelque chose cloche, on ferme avec le code `4403` (un « interdit » côté WebSocket) et on s'arrête. On ne laisse jamais un inconnu entrer dans la salle.

**Étape 2 — accepter et rejoindre.** `accept()` valide officiellement le handshake. Puis `manager.connect` ajoute la connexion à la salle du repas.

**Étape 3 — la boucle.** `while True` tourne tant que la ligne est ouverte. `receive_json()` **attend** un message du client. On nettoie le contenu, on ignore les vides, puis on **enregistre** le message en base. On prépare ensuite la `charge` : un petit dictionnaire avec l'id, le texte, la date (en texte ISO) et l'auteur.

**Étape 4 — diffuser.** On envoie la `charge` à tous les participants de la salle. Tout le monde voit le message instantanément.

Quand le client ferme l'onglet, `receive_json()` lève `WebSocketDisconnect`, qu'on attrape pour retirer proprement la connexion.

### async / await : ne pas bloquer la ligne

> 💡 **Concept**
> `async` et `await` permettent au serveur de gérer **plusieurs conversations en même temps**. Quand le code « attend » (par exemple un message qui n'arrive pas encore), `await` rend la main pour s'occuper des autres connexions au lieu de rester bloqué.

**Analogie.** Un seul serveur de restaurant peut s'occuper de dix tables : pendant qu'une table réfléchit au menu, il va servir une autre table. `await`, c'est ce moment où il « laisse réfléchir » une table sans rester planté devant.

### Pourquoi le chat ouvre ses propres `SessionLocal`

Les routes HTTP reçoivent leur session via `Depends(get_db)`, qui l'ouvre et la ferme automatiquement pour **une** requête. Mais une connexion WebSocket reste ouverte **très longtemps** (des minutes, des heures). Garder une même session de base de données ouverte tout ce temps serait une mauvaise idée : la session deviendrait « périmée » et monopoliserait une connexion à la base.

> ✅ **À retenir**
> Le chat ouvre une session courte avec `SessionLocal()` **juste pour l'authentification au départ**, puis **une nouvelle session à chaque message** à enregistrer, refermée aussitôt dans le `finally`. Une session = une opération courte, jamais une connexion qui dort.

### ✅ Ce qu'il faut retenir

- **HTTP** est ponctuel et à sens unique : le serveur ne peut pas parler spontanément au client.
- **WebSocket** ouvre un canal **permanent et bidirectionnel**, démarré par un **handshake**.
- On organise les connexions en **salles**, une par repas (`meal_id`).
- La **diffusion (broadcast)** renvoie chaque message à tous les participants de la salle.
- Les messages sont **persistés** en base pour pouvoir charger l'historique plus tard.
- Le jeton JWT passe en **paramètre d'URL (`?token=`)** car le WebSocket navigateur n'autorise pas l'en-tête `Authorization`.
- Les 4 étapes : **authentifier avant d'accepter → accepter + rejoindre → boucle réception + persistance → diffuser**.
- `async`/`await` permettent de gérer plusieurs conversations sans blocage.
- Le chat ouvre des **sessions courtes** (`SessionLocal`) car la connexion vit longtemps.

### 📝 Exercices de révision

> 📝 **Exercice**
> Explique avec tes propres mots la différence entre HTTP (la lettre) et WebSocket (le téléphone). Donne un exemple concret tiré de « CuisineEnsemble » où chacun est le bon choix.

> 📝 **Exercice**
> Dans la route WebSocket, pourquoi vérifie-t-on l'authentification **avant** d'appeler `websocket.accept()` et non après ? Que se passerait-il si on inversait l'ordre ?

> 📝 **Exercice**
> Dessine sur papier le schéma d'une salle avec trois participants. Alice envoie « Bonjour ». Trace les flèches : que reçoit le serveur, et à qui renvoie-t-il le message via `broadcast` ?

> 📝 **Exercice**
> Pourquoi le code fait-il `list(self.rooms.get(meal_id, []))` plutôt que de parcourir directement la liste ? Décris un scénario où l'absence de cette copie causerait un bug.


<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

## Module 13 — Les tests automatisés (pytest) et les données de démo (seed)

Notre application « CuisineEnsemble » grandit : inscription, repas, notes, chat… À chaque nouvelle fonctionnalité, il y a un risque de **casser sans le vouloir** quelque chose qui marchait avant. Comment être sûr que tout fonctionne encore, sans tester à la main les dizaines de scénarios à chaque modification ? La réponse tient en deux outils : les **tests automatisés** (pour vérifier le comportement) et le **seed** (pour remplir la base de données de démo). Ce module présente les deux.

### Pourquoi tester automatiquement

> 💡 **Concept**
> Un **test automatisé** est un petit programme qui **vérifie tout seul** qu'une partie de l'application se comporte comme prévu. On le relance autant de fois qu'on veut, en une seconde.

**Analogie.** C'est comme la check-list d'un pilote avant le décollage. Plutôt que de se fier à sa mémoire (« est-ce que j'ai bien tout vérifié ? »), on déroule une liste qui ne ment pas et n'oublie rien.

**Pourquoi c'est précieux.**
- **Non-régression** : on s'assure qu'une nouvelle modification n'a pas **cassé** (« fait régresser ») ce qui marchait. C'est le bénéfice n°1.
- **Confiance** : on peut modifier le code sereinement. Si les tests passent toujours, on n'a rien cassé.

> ✅ **À retenir**
> Tester à la main, c'est lent et on oublie des cas. Tester automatiquement, c'est rapide, fiable et reproductible. C'est ce qui permet de modifier le code **sans peur**.

### Une base de test DÉDIÉE et isolée

On ne teste **jamais** sur la vraie base : on risquerait d'effacer ou de polluer les données réelles. On utilise une **base séparée**, dédiée aux tests.

```python
TEST_DB = f"{settings.postgres_db}_test"
```

> 💡 **Concept**
> Le suffixe **`_test`** sépare clairement la base de test de la vraie. Si la base de prod s'appelle `cuisine`, la base de test s'appelle `cuisine_test`. Aucun risque de confusion.

#### L'isolation : repartir de zéro à chaque test

> 💡 **Concept**
> L'**isolation** signifie qu'un test ne doit **jamais** dépendre d'un autre. Chaque test démarre dans un état propre et prévisible.

**Analogie.** C'est comme une cuisine de restaurant : on nettoie le plan de travail **avant chaque plat**. Sinon, les restes du plat précédent gâcheraient le suivant.

```python
@pytest.fixture(autouse=True)
def _fresh_schema():
    Base.metadata.create_all(bind=engine)   # AVANT le test : on crée toutes les tables
    yield                                    # ici, le test s'exécute
    Base.metadata.drop_all(bind=engine)     # APRÈS le test : on supprime tout
```

Avant chaque test, `create_all` reconstruit un schéma tout neuf et vide. Après le test, `drop_all` efface tout. Le test suivant repart donc d'une base parfaitement propre. Le `yield` marque le moment exact où le test s'exécute : ce qui est **avant** sert de préparation, ce qui est **après** sert de nettoyage.

> 💡 **Concept**
> `autouse=True` veut dire que cette fixture s'applique **automatiquement** à tous les tests, sans qu'on ait à la demander. La remise à zéro est garantie partout.

### Les fixtures pytest : des outils réutilisables

> 💡 **Concept**
> Une **fixture** est un outil **réutilisable** préparé à l'avance pour les tests : une base propre, un faux navigateur, un utilisateur déjà créé… On le « demande » et pytest le fournit.

**Analogie.** Une fixture, c'est la mise en place du cuisinier (la *mise en place*) : les ingrédients épluchés et les ustensiles prêts **avant** de cuisiner. On ne refait pas la préparation à chaque plat.

#### Le client : un faux navigateur

```python
@pytest.fixture
def client():
    def _override_get_db():
        session = TestingSessionLocal()     # une session vers la base de TEST
        try: yield session
        finally: session.close()
    app.dependency_overrides[get_db] = _override_get_db   # on remplace get_db
    with TestClient(app) as test_client: yield test_client
    app.dependency_overrides.clear()        # on nettoie après
```

> 💡 **Concept**
> `TestClient` est un **faux navigateur** : il envoie de vraies requêtes (`/auth/register`, `/auth/login`…) à l'application, mais **sans réseau ni serveur web**. Tout se passe en mémoire, donc très vite.

> 💡 **Concept**
> `dependency_overrides` permet de **remplacer une dépendance** le temps des tests. Ici, on remplace `get_db` (qui pointe vers la vraie base) par `_override_get_db` (qui pointe vers la base de **test**). L'application ne s'en rend même pas compte.

C'est l'astuce centrale : on garde le code de l'application **exactement tel quel**, mais on lui glisse en douce la base de test à la place de la vraie. À la fin, `clear()` rétablit tout.

#### make_user : créer un utilisateur prêt à l'emploi

```python
@pytest.fixture
def make_user(client):
    def _make(nom="Alice", email=None, password="password123", **extra):
        email = email or f"{nom.lower()}@test.fr"
        client.post("/auth/register", json={"nom": nom, "email": email, "password": password, **extra})
        resp = client.post("/auth/login", json={"email": email, "password": password})
        token = resp.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        uid = client.get("/auth/me", headers=headers).json()["id"]
        return {"id": uid, "nom": nom, "email": email, "token": token, "headers": headers}
    return _make
```

Cette fixture **fabrique un utilisateur complet** en une ligne dans les tests. Elle enchaîne trois vraies requêtes : inscription (`/auth/register`), connexion (`/auth/login`) pour récupérer le **jeton**, puis `/auth/me` pour récupérer l'**id**. Elle renvoie un dictionnaire pratique avec l'id, le nom, l'email, le jeton et les `headers` tout prêts pour les requêtes suivantes.

> ✅ **À retenir**
> Grâce à `make_user`, un test n'a pas à réécrire à chaque fois la création d'un compte. Il demande la fixture, appelle `make_user("Bob")`, et reçoit un utilisateur connecté prêt à agir.

### Le test « de bout en bout »

> 💡 **Concept**
> Un test **de bout en bout** (*end-to-end*) vérifie un scénario **complet**, comme le ferait un vrai utilisateur : il passe par les vraies routes HTTP, de l'inscription jusqu'au résultat final.

Comme `make_user` fait de vraies requêtes via `TestClient`, et que `TestClient` traverse toute l'application jusqu'à la base de test, nos tests vérifient la chaîne entière : route → logique → base de données. Ce n'est pas juste un bout de code isolé, c'est le **comportement réel** de l'application.

### Les fichiers de tests du projet

Le projet regroupe ses tests par thème :
- **test_auth** : inscription, connexion, jeton, profil.
- **test_meals** : création de repas, inscription/désinscription, listes.
- **test_ratings** : ajout de notes, et l'unicité (impossible de noter deux fois).
- **test_chat** : historique des messages et accès réservé aux participants.

Chaque fichier couvre les **cas nominaux** (« tout se passe bien ») **et** les **cas limites** (« l'utilisateur n'est pas connecté », « le repas n'existe pas », « on note deux fois »…). Quand on lance la suite, on obtient un résumé du type :

```text
42 passed
```

> ✅ **À retenir**
> « 42 passed » signifie que les 42 tests ont réussi : tous les comportements vérifiés sont conformes. Si un seul échouait, pytest l'indiquerait précisément (quel test, quelle ligne, quelle valeur attendue).

### seed.py : remplir la base de démo

Tester, c'est bien. Mais pour **utiliser** l'application à la main (en développement, en démo), il faut des données : des comptes, des repas, des messages. Les saisir un par un est fastidieux. Le script `seed.py` le fait pour nous.

> 💡 **Concept**
> **« Seed »** signifie « semence » : un script qui **ensemence** la base avec un jeu de données réaliste, en une seule commande.

`seed.py` **remet d'abord la base à zéro**, puis la remplit avec :
- des **utilisateurs** : Alice, Bob, Carla, David, Emma, Farid (tous avec le même mot de passe : `password123`) ;
- des **repas passés et futurs** ;
- des **inscriptions** à ces repas ;
- des **messages** dans les chats.

On obtient ainsi une application « vivante » immédiatement, sans avoir à tout saisir. La commande, dans l'environnement Docker, est :

```bash
docker compose exec backend python seed.py
```

> ⚠️ **Piège courant**
> `seed.py` **EFFACE les données existantes** avant de remplir la base ! Il **remet à zéro**. Ne le lance **jamais** sur une base contenant de vraies données à conserver. C'est un outil de **développement et de démo**, pas de production.

### ✅ Ce qu'il faut retenir

- Les **tests automatisés** donnent la **non-régression** et la **confiance** : on modifie sans peur.
- On utilise une **base de test dédiée** (suffixe **`_test`**), jamais la vraie.
- L'**isolation** recrée le schéma **avant** chaque test (`create_all`) et le supprime **après** (`drop_all`), via une fixture `autouse=True`.
- Une **fixture** est un outil réutilisable préparé d'avance (base propre, client, utilisateur).
- **`TestClient`** est un faux navigateur ; **`dependency_overrides`** remplace `get_db` par la base de test.
- `make_user` fabrique un utilisateur connecté en une ligne ; les tests sont **de bout en bout**.
- Les fichiers **test_auth / test_meals / test_ratings / test_chat** couvrent cas nominaux **et** limites ; « **42 passed** » = tout réussit.
- **`seed.py`** remet à zéro puis remplit la base de démo (Alice, Bob… mot de passe `password123`) ; il **efface** les données existantes.

### 📝 Exercices de révision

> 📝 **Exercice**
> Avec tes mots, explique ce qu'est la « non-régression » et pourquoi c'est la raison principale d'écrire des tests.

> 📝 **Exercice**
> Pourquoi recrée-t-on le schéma **avant chaque** test au lieu de le faire une seule fois au début de toute la suite ? Quel problème l'isolation évite-t-elle ?

> 📝 **Exercice**
> Explique le rôle de `dependency_overrides[get_db]`. Que se passerait-il, selon toi, si on l'oubliait et que les tests utilisaient la vraie base ?

> 📝 **Exercice**
> Un collègue veut remplir sa base locale avec des données de démo, mais il a déjà saisi à la main des repas importants. Que lui réponds-tu avant qu'il lance `seed.py` ?


<div style="page-break-after: always;"></div>

# Partie IV — Le frontend (ce que l'on voit)



<div style="page-break-after: always;"></div>

## Module 14 — React : les fondations (composants, état, hooks)

Jusqu'ici, nous avons surtout parlé du serveur (le « back-end ») : la base de données, les modèles, les routes. Mais l'utilisateur, lui, ne voit jamais le serveur. Il voit une page, des boutons, des cartes de repas, un chat. Toute cette partie visible s'appelle le **front-end**, et dans le projet CuisineEnsemble, elle est construite avec un outil nommé **React**. Ce module explique React totalement de zéro, sans rien supposer connu.

### Une page web « à l'ancienne » contre une Single Page Application

Avant React, un site web classique fonctionnait ainsi : à chaque clic sur un lien, le navigateur demandait une **nouvelle page complète** au serveur, l'écran devenait blanc une fraction de seconde, puis la page entière se rechargeait. C'est lent et un peu désagréable.

Une **Single Page Application** (SPA, « application à page unique ») fonctionne autrement. Le navigateur télécharge **une seule fois** un gros fichier JavaScript. Ensuite, quand vous cliquez quelque part, ce n'est plus le serveur qui renvoie une page : c'est le JavaScript qui **redessine** la partie de l'écran qui change. L'écran ne devient jamais blanc, tout est fluide, comme dans une application de téléphone.

> 💡 **Concept**
> Une SPA charge le code une fois, puis met à jour l'affichage toute seule, dans le navigateur. Le serveur n'envoie plus des pages HTML entières, mais seulement des **données** (souvent en JSON). CuisineEnsemble est une SPA : la barre de navigation reste affichée pendant que le contenu change.

### Qu'est-ce que React ?

**Définition.** React est une **bibliothèque** JavaScript dont le seul travail est de construire et de mettre à jour l'interface (ce que l'utilisateur voit). « Bibliothèque » veut dire : un ensemble d'outils tout prêts que l'on appelle quand on en a besoin.

**Analogie.** React est le chef de rang qui dresse les assiettes : on lui donne les ingrédients (les données), et il les dispose joliment sur l'assiette (l'écran). Si un ingrédient change, il ne refait pas toute l'assiette : il remplace seulement ce qui a bougé.

**Pourquoi React ?** Parce que mettre à jour une page « à la main » en JavaScript pur devient vite un casse-tête : il faut retrouver chaque élément, le modifier, ne rien oublier. React fait cela pour nous : on décrit **à quoi la page doit ressembler** selon les données, et React synchronise l'écran.

### Le composant : une fonction qui renvoie du JSX

La brique de base de React est le **composant**.

**Définition.** Un composant est une **fonction JavaScript** qui renvoie une description d'écran, écrite dans un langage qui ressemble à du HTML mais vit à l'intérieur du JavaScript : le **JSX**.

Voici le plus petit composant réel du projet, la garde de route (fichier `components/ProtectedRoute.jsx`), simplifié à sa structure :

```jsx
// Un composant = une fonction dont le nom commence par une MAJUSCULE.
export default function ProtectedRoute({ children }) {
  // ... du code JavaScript normal ici ...
  return children   // ce que le composant "affiche"
}
```

Le `return` ne renvoie pas un nombre ou un texte, mais du **JSX** : des balises qui décrivent l'écran. Exemple tiré de la page de connexion (`pages/Login.jsx`) :

```jsx
return (
  <div className="ce-auth-card">
    <h2>Bon retour !</h2>
    <p>Connectez-vous pour rejoindre un repas.</p>
  </div>
)
```

> 💡 **Concept**
> Le JSX, c'est du HTML écrit dans du JavaScript. Petite différence à connaître : en JSX, l'attribut HTML `class` devient `className` (car `class` est un mot réservé en JavaScript). C'est pourquoi on voit partout `className="card"` et jamais `class="card"`.

> ⚠️ **Piège courant**
> Le nom d'un composant doit **commencer par une majuscule** (`NavBar`, `MealList`). React utilise cette majuscule pour distinguer vos composants des balises HTML ordinaires (`div`, `p`). Une fonction `navBar` minuscule ne serait pas reconnue comme composant.

### Les props : les données qu'un parent passe à son enfant

Un composant peut en utiliser un autre, comme une boîte qui en contient d'autres. Pour transmettre des informations du composant « parent » vers le composant « enfant », on utilise les **props** (abréviation de *properties*, propriétés).

**Analogie.** Les props sont aux composants ce que les attributs sont aux balises HTML. Dans `<img src="chat.png" />`, `src` est un attribut. Dans `<Chat mealId={5} />`, `mealId` est une prop.

Exemple réel : la page détail affiche le chat d'un repas en lui passant l'identifiant du repas :

```jsx
<Chat mealId={meal.id} />
```

Et le composant `Chat` (fichier `components/Chat.jsx`) **reçoit** cette prop :

```jsx
export default function Chat({ mealId }) {   // mealId arrive de l'extérieur
  // on l'utilise pour charger les messages du bon repas
  api.get(`/meals/${mealId}/messages`)
}
```

Il existe une prop spéciale, `children` : elle représente ce qu'on a écrit **entre** les balises ouvrante et fermante. Dans `App.jsx`, on écrit `<ProtectedRoute><MealList /></ProtectedRoute>` : ici `<MealList />` devient le `children` de `ProtectedRoute`.

> ⚠️ **Piège courant**
> Les props vont **toujours du parent vers l'enfant**, dans un seul sens. Un enfant ne peut pas modifier directement les props qu'il reçoit. Pour faire « remonter » une information vers le parent, on passe une fonction en prop (le parent fournit une fonction, l'enfant l'appelle).

### L'état (state) : la mémoire qui redessine l'écran

Les props viennent de l'extérieur et ne changent pas du point de vue de l'enfant. Mais un composant a souvent besoin de sa **propre mémoire** qui évolue : le texte tapé dans un champ, la liste des repas reçus, le fait d'être « en train de charger ». C'est l'**état** (en anglais *state*).

**Définition.** L'état est une donnée appartenant au composant qui, **lorsqu'elle change, déclenche un re-dessin** automatique du composant à l'écran.

**Analogie.** L'état est le panneau d'affichage d'une gare. Quand l'horaire d'un train change (la donnée), le panneau se met à jour tout seul (l'écran). Vous n'allez pas réécrire le panneau à la main : il réagit au changement de donnée.

### Rendu et re-rendu

Deux mots de vocabulaire essentiels :

- **Le rendu** : c'est l'action, pour React, d'exécuter la fonction du composant et d'afficher le JSX renvoyé. Le **premier** rendu, quand le composant apparaît à l'écran, s'appelle le **montage**.
- **Le re-rendu** : c'est quand React **ré-exécute** la fonction du composant pour mettre l'écran à jour. Cela arrive quand l'état change, ou quand une prop change.

> 💡 **Concept**
> Règle d'or de React : **on ne touche pas l'écran à la main**. On change l'état, et React re-dessine l'écran à partir du nouvel état. L'écran est toujours le « reflet » de l'état.

Pour gérer état, effets et autres, React fournit des fonctions spéciales appelées **hooks** (« crochets »). Leur nom commence toujours par `use`. Voyons les plus importants, tous présents dans le projet.

### useState : créer une donnée d'état

`useState` crée une variable d'état et la fonction qui permet de la changer.

```jsx
const [email, setEmail] = useState('')
```

Lisons cette ligne (tirée de `pages/Login.jsx`) :
- `useState('')` crée un état dont la valeur de départ est une chaîne vide.
- Il renvoie un tableau de deux éléments : la **valeur actuelle** (`email`) et une **fonction pour la modifier** (`setEmail`).
- Le `[a, b] = ...` est une « déstructuration » : on nomme les deux cases du tableau d'un coup.

Pour changer la valeur, on **n'écrit jamais** `email = 'autre'`. On appelle :

```jsx
setEmail('contact@exemple.fr')   // change la valeur ET re-dessine le composant
```

Autre exemple, dans `pages/MealList.jsx`, l'état contient une liste :

```jsx
const [meals, setMeals] = useState([])   // au départ, liste vide
// ... plus tard, quand l'API répond :
setMeals(res.data)                       // remplit la liste -> l'écran se met à jour
```

> ⚠️ **Piège courant**
> Modifier la variable directement (`email = '...'`) **ne fait rien** : React ne le « voit » pas et ne re-dessine pas. Il **faut** passer par la fonction `setXxx`. C'est le seul moyen de prévenir React qu'il doit rafraîchir l'écran.

### Le formulaire contrôlé : value + onChange

Grâce à `useState`, on construit un **formulaire contrôlé** : c'est React qui détient la valeur du champ, pas le navigateur. On relie le champ à l'état dans les deux sens.

```jsx
<input
  type="email"
  value={email}                              // l'écran affiche la valeur de l'état
  onChange={(e) => setEmail(e.target.value)} // chaque frappe met à jour l'état
/>
```

Le mécanisme : l'utilisateur tape une lettre → l'évènement `onChange` se déclenche → `setEmail` enregistre le nouveau texte dans l'état → React re-dessine → le `value` du champ reflète le nouvel état. La boucle est complète.

> 💡 **Concept**
> Dans un formulaire contrôlé, l'état est la **source de vérité** : ce qui est affiché vient toujours de l'état. C'est précieux : on peut vider un champ d'un seul `setText('')`, ou valider sa valeur avant envoi, parce qu'on la connaît à tout instant.

### useEffect : agir « à côté » de l'affichage

Un composant sert d'abord à afficher. Mais parfois il doit faire autre chose : aller chercher des données sur le serveur, ouvrir une connexion, démarrer une minuterie. Ces actions, qui sortent du simple affichage, s'appellent des **effets de bord**. On les place dans `useEffect`.

**Définition.** `useEffect(fonction, dépendances)` exécute `fonction` **après** le rendu, et la ré-exécute selon le tableau des **dépendances**.

Le tableau des dépendances est crucial :
- `[]` (vide) : l'effet ne s'exécute **qu'une fois**, au montage. Idéal pour charger des données au démarrage.
- `[token]` : l'effet se ré-exécute **chaque fois que `token` change**.

Exemple réel, le chargement de la liste des repas (`pages/MealList.jsx`) :

```jsx
useEffect(() => {
  api.get('/meals')
    .then((res) => setMeals(res.data))          // succès : on range les repas dans l'état
    .catch(() => setError('Impossible de charger les repas.')) // échec : message d'erreur
    .finally(() => setLoading(false))           // dans tous les cas : on arrête le "Chargement…"
}, [])   // [] vide => au montage seulement
```

Pourquoi `[]` ici ? Parce qu'on veut charger la liste **une seule fois**, quand la page apparaît. Sans tableau du tout, l'effet tournerait à chaque rendu, ce qui relancerait l'appel réseau en boucle.

#### La fonction de nettoyage (return)

Certains effets « laissent quelque chose d'allumé » : une connexion ouverte, une minuterie en marche. Il faut pouvoir l'éteindre quand le composant disparaît (on dit qu'il est **démonté**). Pour cela, l'effet peut **renvoyer une fonction** : c'est la fonction de nettoyage.

Exemple réel, le chat en temps réel (`components/Chat.jsx`) :

```jsx
useEffect(() => {
  const ws = new WebSocket(`${WS_BASE}/ws/meals/${mealId}/chat?token=${token}`)
  wsRef.current = ws
  ws.onmessage = (event) => {
    const msg = JSON.parse(event.data)        // un message arrive du serveur
    setMessages((prev) => [...prev, msg])     // on l'ajoute à la liste
  }
  return () => ws.close()   // NETTOYAGE : on ferme la connexion au démontage
}, [mealId, token])         // se relance si on change de repas ou de jeton
```

À chaque fois que `mealId` ou `token` change, React **nettoie d'abord** (ferme l'ancienne connexion) **puis** relance l'effet (ouvre la nouvelle). Sans ce nettoyage, on accumulerait des connexions fantômes.

> ⚠️ **Piège courant**
> Oublier la fonction de nettoyage cause des **fuites** : connexions jamais fermées, minuteries qui continuent, doublons d'évènements. Dès qu'un effet « démarre » quelque chose de durable, prévoyez le `return () => ...` qui l'arrête.

### useRef : garder une valeur sans re-dessiner

`useRef` crée une « boîte » qui conserve une valeur **entre les rendus**, mais dont le changement **ne déclenche pas** de re-rendu.

Deux usages réels dans `Chat.jsx` :

```jsx
const wsRef = useRef(null)     // garde la connexion WebSocket vivante entre les rendus
const bottomRef = useRef(null) // pointera vers un élément du DOM (le bas de la liste)
```

Premier usage : mémoriser un objet (la connexion) sans vouloir re-dessiner. On accède à la valeur via `.current` :

```jsx
wsRef.current.send(JSON.stringify({ contenu }))   // on utilise la connexion stockée
```

Second usage : tenir une **référence à un élément réel de la page**, pour agir dessus. On attache la ref à une balise, puis on s'en sert pour faire défiler l'écran jusqu'au dernier message :

```jsx
<div ref={bottomRef} />   // on "accroche" la ref à cet élément
// ailleurs :
bottomRef.current?.scrollIntoView({ behavior: 'smooth' })  // on défile jusqu'à lui
```

> 💡 **Concept**
> Différence clé : changer un **state** redessine l'écran ; changer une **ref** ne redessine rien. On choisit `useRef` pour ce qui doit survivre aux rendus sans déclencher d'affichage (une connexion, un élément du DOM, un compteur interne).

### useCallback et useMemo : éviter de refaire le même travail

À chaque re-rendu, React ré-exécute toute la fonction du composant : les fonctions internes sont recréées, les calculs refaits. La plupart du temps ce n'est pas grave, mais pour les calculs coûteux ou les fonctions utilisées comme dépendances, on peut les **mémoriser**.

`useMemo` mémorise le **résultat d'un calcul** et ne le refait que si une dépendance change. Exemple réel (`pages/MealList.jsx`), le comptage des repas par filtre :

```jsx
const compte = useMemo(() => {
  const c = {}
  for (const f of FILTRES) c[f.key] = meals.filter(f.match).length
  return c
}, [meals])   // ne recalcule que si "meals" change
```

`useCallback` mémorise une **fonction** (et non son résultat), pour garder la même fonction d'un rendu à l'autre tant que ses dépendances ne changent pas :

```jsx
const load = useCallback(() => {
  // ... va chercher les données de l'élément "id" ...
}, [id])   // nouvelle fonction seulement si "id" change
```

> ⚠️ **Piège courant**
> N'enrobez pas tout dans `useMemo`/`useCallback` « au cas où ». Ils ont eux-mêmes un coût et compliquent la lecture. On les réserve aux calculs lourds et aux fonctions passées comme dépendances d'un autre hook. Pour un débutant : commencez sans, ajoutez-les seulement si un vrai besoin apparaît.

### Le rendu conditionnel : afficher selon une condition

Souvent, on veut afficher une chose **ou** une autre selon l'état. Deux écritures JSX servent à cela.

Le **ternaire** `condition ? <A/> : <B/>` (si… sinon…). Dans `NavBar.jsx`, on montre un bloc différent selon que l'utilisateur est connecté :

```jsx
{token ? (
  <button onClick={handleLogout}>Déconnexion</button>   // si connecté
) : (
  <Link to="/login">Connexion</Link>                    // sinon
)}
```

Le **et logique** `condition && <A/>` (afficher seulement si vrai). Dans `MealList.jsx` :

```jsx
{error && <div className="alert alert-danger">{error}</div>}
```

Si `error` est `null`, rien ne s'affiche ; s'il contient un message, le bloc rouge apparaît.

> ⚠️ **Piège courant**
> Avec `&&`, attention aux nombres : `{meals.length && <Liste/>}` affichera le chiffre `0` à l'écran quand la liste est vide, car `0` est « faux mais affichable ». Préférez une vraie comparaison : `{meals.length > 0 && <Liste/>}`.

### Les listes avec .map() et la key

Pour afficher une liste d'éléments, on transforme un tableau de données en un tableau de JSX avec `.map()`. Exemple réel des cartes de repas (`MealList.jsx`, simplifié) :

```jsx
{visibles.map((m) => (
  <div className="col-md-6 col-lg-4" key={m.id}>
    <h5>{m.titre}</h5>
  </div>
))}
```

Chaque élément produit reçoit une prop spéciale `key`. La `key` est un **identifiant unique et stable** (ici `m.id`, l'identifiant du repas) qui permet à React de suivre chaque élément quand la liste change (ajout, suppression, tri).

> ⚠️ **Piège courant**
> Ne prenez pas l'index de la boucle comme `key` si la liste peut changer d'ordre ou se voir retirer des éléments : React s'emmêle et peut afficher de mauvaises données. Utilisez un identifiant propre à la donnée, comme `m.id`.

### Les gestionnaires d'événements

Pour réagir aux actions de l'utilisateur, on attache des **gestionnaires d'événements** : `onClick` (clic), `onChange` (saisie), `onSubmit` (envoi de formulaire).

```jsx
<button onClick={() => setFiltre(f.key)}>Filtrer</button>   // au clic, change le filtre
```

Cas important : l'envoi d'un formulaire. Par défaut, soumettre un formulaire recharge toute la page (comportement « à l'ancienne »). Dans une SPA, on ne veut pas cela. On appelle donc `e.preventDefault()` pour **annuler ce comportement par défaut**. Exemple réel (`Login.jsx`) :

```jsx
const handleSubmit = async (e) => {
  e.preventDefault()        // empêche le rechargement de la page
  await login(email, password)
  navigate('/meals')        // puis on navigue nous-mêmes
}
// ...
<form onSubmit={handleSubmit}> ... </form>
```

> ✅ **À retenir**
> `e.preventDefault()` dans `onSubmit` est presque toujours présent dans une SPA : sans lui, la page se rechargerait et le code suivant ne s'exécuterait jamais.

> 📝 **Exercice**
> Dans `pages/Login.jsx`, repérez les trois `useState` (`email`, `password`, `error`). Pour chacun, dites quelle est sa valeur de départ et à quel moment précis sa fonction `setXxx` est appelée. Lequel sert à un formulaire contrôlé, lequel sert à afficher un message ?

### ✅ Ce qu'il faut retenir

- Une **SPA** charge son code une fois puis met à jour l'écran toute seule ; CuisineEnsemble en est une.
- **React** est une bibliothèque qui synchronise l'écran avec les données. On décrit l'écran, React le dessine.
- Un **composant** est une fonction (nom en majuscule) qui renvoie du **JSX** (du HTML dans du JavaScript ; `class` devient `className`).
- Les **props** vont du parent vers l'enfant, comme les attributs d'une balise ; `children` est le contenu placé entre les balises.
- L'**état** (`useState`) est la mémoire du composant : le modifier via `setXxx` déclenche un **re-rendu**. On ne touche jamais l'écran à la main.
- Un **formulaire contrôlé** relie `value` (affichage depuis l'état) et `onChange` (mise à jour de l'état).
- `useEffect` exécute des **effets de bord** ; le tableau de dépendances (`[]` au montage, `[token]` au changement) décide quand ; le `return` fournit le **nettoyage**.
- `useRef` garde une valeur (ou un élément du DOM) **sans** re-dessiner.
- `useMemo`/`useCallback` **mémorisent** un calcul / une fonction, à réserver aux vrais besoins.
- **Rendu conditionnel** (`? :` et `&&`), **listes** avec `.map()` et `key` unique, **événements** (`onClick`, `onChange`, `onSubmit` + `e.preventDefault()`).

### 📝 Exercices de révision

1. Expliquez avec vos mots la différence entre une **prop** et un **état**. Donnez un exemple de chacun pris dans le composant `Chat.jsx`.
2. Dans le `useEffect` de `MealList.jsx`, le tableau de dépendances est `[]`. Que se passerait-il si on l'enlevait complètement ? Et si on mettait `[meals]` ?
3. Pourquoi le `useEffect` du chat renvoie-t-il `() => ws.close()` ? Décrivez l'ordre des opérations quand l'utilisateur passe du repas 3 au repas 7 (changement de `mealId`).
4. Réécrivez la condition `{error && <div>{error}</div>}` avec un ternaire qui affiche le bloc d'erreur si `error` existe, et `null` sinon.
5. Dans `MealList.jsx`, pourquoi la `key` est-elle `m.id` et non l'index de la boucle ? Décrivez un cas où l'index poserait problème.
6. Citez un emploi de `useState`, un de `useRef` et un de `useMemo` présents dans le projet, et justifiez en une phrase le choix du hook dans chaque cas.


<div style="page-break-after: always;"></div>

## Module 15 — Structure du frontend : démarrage, routes, contexte, appels API

Au module précédent, nous avons appris ce qu'est un composant React et comment il fonctionne. Mais une application complète, ce n'est pas un composant isolé : c'est une **organisation** de fichiers qui collaborent. Comment l'application démarre-t-elle ? Comment passe-t-on d'une page à l'autre ? Comment chaque écran connaît-il l'utilisateur connecté ? Comment parle-t-on au serveur ? Ce module répond à ces questions en lisant, fichier par fichier, la vraie structure de CuisineEnsemble.

### main.jsx : le point d'entrée

Tout commence par un seul fichier : `src/main.jsx`. C'est le **point d'entrée**, le tout premier code exécuté quand le navigateur charge l'application.

```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'

// Styles Bootstrap (framework CSS) importés une seule fois, globalement.
import 'bootstrap/dist/css/bootstrap.min.css'
// Styles Leaflet (indispensables au bon affichage des cartes).
import 'leaflet/dist/leaflet.css'
// Notre thème maison, APRÈS Bootstrap pour le surcharger (look moderne).
import './styles/theme.css'

import App from './App.jsx'
import { AuthProvider } from './context/AuthContext.jsx'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <AuthProvider>
        <App />
      </AuthProvider>
    </BrowserRouter>
  </React.StrictMode>,
)
```

Décortiquons. La page HTML de départ ne contient qu'une boîte vide : `<div id="root"></div>`. La ligne `document.getElementById('root')` retrouve cette boîte, et `ReactDOM.createRoot(...).render(...)` y **injecte** toute l'application React. C'est le **montage** : à partir de là, React prend le contrôle du contenu.

#### Les imports CSS globaux

Les trois lignes `import '....css'` chargent des feuilles de style pour **toute** l'application. **L'ordre compte** : Bootstrap (le framework de mise en forme) d'abord, Leaflet (les cartes) ensuite, et notre thème maison **en dernier** — car le dernier chargé peut « surcharger » (remplacer) les règles des précédents. On importe ces CSS une seule fois, ici, plutôt que dans chaque composant.

#### L'emboîtement des composants

Le cœur de `main.jsx` est une série de balises imbriquées, comme des poupées russes :

- `<React.StrictMode>` : un mode de vérification qui aide à repérer les erreurs pendant le développement.
- `<BrowserRouter>` : active la **navigation par URL**. Tout ce qui est à l'intérieur peut désormais avoir des « pages ».
- `<AuthProvider>` : rend l'**état de connexion** (jeton, utilisateur) disponible partout à l'intérieur.
- `<App />` : l'application elle-même.

> 💡 **Concept**
> L'ordre d'emboîtement n'est pas arbitraire. Un composant ne peut utiliser que ce que ses **parents** lui fournissent. `App` est à l'intérieur de `BrowserRouter` et de `AuthProvider` : il pourra donc à la fois naviguer entre pages **et** lire l'état de connexion. Inverser l'ordre casserait l'un ou l'autre.

### App.jsx : la carte des routes

`App.jsx` est le composant racine. Son rôle : afficher la barre de navigation, puis décider **quel composant montrer selon l'URL**. C'est le travail de React Router.

```jsx
<NavBar />
<Routes>
  <Route path="/" element={<Navigate to="/meals" replace />} />
  <Route path="/login" element={<Login />} />
  <Route path="/register" element={<Register />} />
  <Route path="/meals" element={<ProtectedRoute><MealList /></ProtectedRoute>} />
  <Route path="/map" element={<ProtectedRoute><MapPage /></ProtectedRoute>} />
  <Route path="/meals/new" element={<ProtectedRoute><MealCreate /></ProtectedRoute>} />
  <Route path="/meals/:id" element={<ProtectedRoute><MealDetail /></ProtectedRoute>} />
  <Route path="/users/:id" element={<ProtectedRoute><UserProfile /></ProtectedRoute>} />
</Routes>
```

**Analogie.** `<Routes>` est un aiguillage de gare et chaque `<Route>` est une voie. React Router regarde l'URL dans la barre d'adresse et envoie l'utilisateur sur la voie qui correspond. `NavBar` est **hors** de `<Routes>` : elle reste donc affichée quelle que soit la page (elle ne change jamais).

Lisons quelques routes :
- `path="/"` avec `<Navigate to="/meals" replace />` : la racine **redirige** automatiquement vers la liste des repas. `replace` évite d'ajouter une entrée dans l'historique (le bouton « précédent » ne revient pas sur `/`).
- `path="/login"` → affiche `<Login />`. Aucune protection : c'est une page **publique**.
- `path="/meals/:id"` : le `:id` est un **paramètre dynamique**. Une seule route gère `/meals/1`, `/meals/42`, etc. La page `MealDetail` lira ce numéro pour charger le bon repas.

#### Routes publiques contre routes protégées

Comparez deux lignes :

```jsx
<Route path="/login" element={<Login />} />                                    // publique
<Route path="/meals" element={<ProtectedRoute><MealList /></ProtectedRoute>} /> // protégée
```

La différence est l'enveloppe `<ProtectedRoute>...</ProtectedRoute>`. La page protégée n'est servie qu'à un utilisateur connecté. C'est exactement l'usage de la prop `children` vue au module précédent : `<MealList />` est le `children` de `ProtectedRoute`.

> ⚠️ **Piège courant**
> Une route protégée côté front-end **cache** une page, mais ne **sécurise** rien à elle seule : un utilisateur malin pourrait contourner l'interface. La vraie sécurité reste côté serveur (vérification du jeton à chaque requête, vue dans les modules back-end). La route protégée est un confort d'affichage, pas un verrou.

### context/AuthContext.jsx : la mémoire partagée

Problème concret : la `NavBar` doit connaître le nom de l'utilisateur, `ProtectedRoute` doit savoir s'il y a un jeton, la page `Login` doit pouvoir connecter quelqu'un. Ces composants sont à des endroits très différents de l'application. Comment partagent-ils la même information de connexion ?

Une mauvaise solution serait de faire descendre le jeton de parent en enfant, prop après prop, à travers tous les niveaux. On appelle cela le **prop drilling** (« forage de props ») : pénible, fragile, et la plupart des composants traversés n'en ont même pas besoin.

**La solution : le Context.** Un **Context** React est une **mémoire partagée** : une valeur déposée à un endroit haut de l'arbre et lisible directement par n'importe quel composant en dessous, sans la faire transiter.

**Analogie.** Le prop drilling, c'est se passer un message de main en main dans toute une file de personnes. Le Context, c'est un haut-parleur : on parle une fois, tout le monde dans la salle entend, sans intermédiaire.

```jsx
const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  // Le jeton survit au rechargement car il est lu dans localStorage.
  const [token, setToken] = useState(() => localStorage.getItem('token'))
  const [user, setUser] = useState(null)

  const fetchMe = async () => {
    const res = await api.get('/auth/me')
    setUser(res.data)
  }

  // Au chargement (ou si le token change), récupère le profil si on a un jeton.
  useEffect(() => {
    if (token && !user) fetchMe().catch(() => logout())
  }, [token])

  const login = async (email, password) => {
    const res = await api.post('/auth/login', { email, password })
    localStorage.setItem('token', res.data.access_token)
    setToken(res.data.access_token)
    await fetchMe()
  }

  const logout = () => {
    localStorage.removeItem('token')
    setToken(null)
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ token, user, register, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  return useContext(AuthContext)
}
```

#### localStorage : survivre au rechargement

L'état React (`useState`) est **perdu** dès qu'on recharge la page : tout repart de zéro. Or on ne veut pas que l'utilisateur soit déconnecté à chaque rafraîchissement. La solution est le **localStorage**, un petit coffre-fort du navigateur qui **garde ses données même après fermeture**.

Remarquez la valeur de départ de `token` :

```jsx
const [token, setToken] = useState(() => localStorage.getItem('token'))
```

On passe une **fonction** à `useState` : au tout premier rendu, React l'appelle pour lire le jeton éventuellement sauvegardé. Si l'utilisateur s'était déjà connecté, son jeton est récupéré et il reste connecté. C'est pourquoi `login` fait `localStorage.setItem('token', ...)` (on range le jeton) et `logout` fait `localStorage.removeItem('token')` (on le supprime).

#### login, logout, register, fetchMe

Quatre actions sont exposées :
- `login(email, password)` : appelle le serveur, récupère le jeton, le sauvegarde dans le localStorage **et** dans l'état, puis charge le profil avec `fetchMe`.
- `logout()` : efface le jeton du localStorage et remet l'état à vide. L'utilisateur est déconnecté.
- `register(data)` : crée un compte côté serveur.
- `fetchMe()` : demande le profil de l'utilisateur connecté via `/auth/me` et le range dans `user`.

Le `useEffect` à `[token]` orchestre tout : dès qu'un jeton apparaît (au démarrage depuis le localStorage, ou après un `login`) et qu'on n'a pas encore le profil, il appelle `fetchMe`. Si la récupération échoue (jeton expiré, par exemple), il `logout` proprement.

#### Le hook useAuth

La dernière ligne crée un raccourci :

```jsx
export function useAuth() {
  return useContext(AuthContext)
}
```

Au lieu d'écrire `useContext(AuthContext)` partout, chaque composant écrit simplement `const { user } = useAuth()`. On le voit dans `NavBar.jsx`, `ProtectedRoute.jsx`, `Login.jsx`, `Chat.jsx` : tous lisent la même mémoire partagée par ce hook.

> ✅ **À retenir**
> Le schéma est : `createContext` crée le canal, `AuthProvider` y dépose la valeur (via `<...Provider value={...}>`), et `useAuth()` la lit de n'importe où en dessous. Le Context résout le prop drilling pour les données **vraiment globales** comme la connexion.

> ⚠️ **Piège courant**
> Tout ce qui est dans la valeur du Provider est partagé. Si cette valeur change, **tous** les composants qui font `useAuth()` se re-dessinent. Le Context est donc parfait pour des données qui changent rarement (l'utilisateur connecté), mais à éviter pour des données qui changent à chaque frappe au clavier.

### api/client.js : parler au serveur, avec le jeton automatique

Le front-end et le back-end sont deux programmes séparés. Pour communiquer, le front envoie des requêtes HTTP au serveur. On utilise pour cela **axios**, une bibliothèque qui simplifie ces requêtes. Tout est centralisé dans `src/api/client.js`.

```jsx
import axios from 'axios'

// URL de l'API lue depuis la variable d'environnement (jamais en dur).
const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Instance axios partagée par toute l'application.
const api = axios.create({ baseURL: apiUrl })

// Intercepteur : ajoute automatiquement le jeton JWT à chaque requête.
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api
```

#### Une instance partagée

`axios.create({ baseURL: apiUrl })` fabrique une instance configurée une fois pour toutes. Le `baseURL` est l'adresse de base : ainsi, ailleurs dans le code, on écrit `api.get('/meals')` au lieu de répéter `http://localhost:8000/meals` partout. Si l'adresse du serveur change, on ne la modifie qu'à un seul endroit.

#### L'intercepteur : le timbre collé automatiquement

Le bloc le plus astucieux est l'**intercepteur**. Beaucoup de routes du serveur sont protégées : elles exigent que la requête porte le jeton (l'en-tête `Authorization: Bearer ...`). Le coller à la main dans chaque appel serait fastidieux et source d'oublis.

`api.interceptors.request.use(...)` installe une fonction qui s'exécute **avant chaque requête sortante**. Elle lit le jeton dans le localStorage et, s'il existe, l'ajoute aux en-têtes. La requête part ensuite, équipée de son jeton.

**Analogie.** L'intercepteur est l'employé d'un service courrier qui colle automatiquement le bon timbre sur chaque enveloppe avant l'envoi. Vous écrivez la lettre (`api.get('/meals')`), il s'occupe de l'affranchir.

> 💡 **Concept**
> Grâce à l'intercepteur, tout le reste du code ignore complètement le jeton. `api.get('/meals')` dans `MealList` ou `api.get('/auth/me')` dans `AuthContext` sont automatiquement authentifiés. C'est la « source unique » qui gère l'authentification des requêtes.

### components/ProtectedRoute.jsx : la garde de route

Revenons à la protection des pages, maintenant qu'on connaît `useAuth`.

```jsx
import { Navigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

export default function ProtectedRoute({ children }) {
  const { token } = useAuth()
  if (!token) {
    return <Navigate to="/login" replace />
  }
  return children
}
```

Le composant lit le `token` dans la mémoire partagée. Deux cas :
- **Pas de jeton** : il renvoie `<Navigate to="/login" replace />`, ce qui **redirige** l'utilisateur vers la page de connexion. `replace` évite de polluer l'historique.
- **Un jeton existe** : il renvoie simplement `children`, c'est-à-dire la page demandée (`<MealList />`, etc.).

C'est exactement le mécanisme `children` du module précédent, mis au service de la sécurité d'affichage.

### components/NavBar.jsx : un affichage qui dépend de la connexion

La barre de navigation est un bel exemple de **rendu conditionnel** alimenté par le Context.

```jsx
const { token, user, logout } = useAuth()
const navigate = useNavigate()

const handleLogout = () => {
  logout()
  navigate('/login')
}
```

Elle lit `token`, `user` et `logout` depuis `useAuth`. Selon la présence du jeton, elle affiche des liens différents :

```jsx
{token ? (
  <>
    <span>{user ? user.nom : ''}</span>
    <button onClick={handleLogout}>Déconnexion</button>
  </>
) : (
  <>
    <NavLink to="/login">Connexion</NavLink>
    <Link to="/register">Inscription</Link>
  </>
)}
```

Connecté : on voit le nom de l'utilisateur et un bouton « Déconnexion » (qui appelle `logout` puis redirige). Déconnecté : on voit « Connexion » et « Inscription ». Les liens de menu (Repas, Carte, Proposer) n'apparaissent eux aussi que si `token` existe, grâce à `{token && <NavLink ...>}`.

#### Link, NavLink et useNavigate

Trois outils de navigation de React Router cohabitent :
- `Link` : un lien cliquable qui change l'URL **sans recharger** la page (au lieu d'un `<a>` classique qui rechargerait tout).
- `NavLink` : comme `Link`, mais il « sait » s'il pointe vers la page active (utile pour le mettre en surbrillance).
- `useNavigate` : permet de naviguer **depuis du code** (pas via un clic sur un lien), par exemple `navigate('/login')` après une déconnexion.

> ⚠️ **Piège courant**
> Dans une SPA, on n'utilise pas la balise `<a href="...">` pour la navigation interne : elle provoque un rechargement complet qui détruit l'état React (et déconnecterait l'utilisateur de l'expérience fluide). On utilise `Link`/`NavLink` pour les liens, et `useNavigate` pour la navigation programmée.

### import.meta.env.VITE_API_URL : les variables d'environnement avec Vite

Vous avez croisé `import.meta.env.VITE_API_URL` deux fois (dans `client.js` et dans `Chat.jsx`). C'est une **variable d'environnement** lue par **Vite**, l'outil qui assemble et lance le front-end.

L'idée : l'adresse du serveur n'est pas la même en développement (`http://localhost:8000`) et en production (un vrai domaine). Plutôt que de l'écrire « en dur » dans le code, on la place dans un fichier `.env`. Vite remplace alors `import.meta.env.VITE_API_URL` par sa valeur au moment de la construction.

```jsx
const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
```

Le `|| 'http://localhost:8000'` est une **valeur de repli** : si la variable n'est pas définie, on utilise l'adresse locale par défaut. Pratique pour développer sans configuration.

> ⚠️ **Piège courant**
> Avec Vite, seules les variables **préfixées par `VITE_`** sont exposées au code du navigateur. Une variable nommée `API_URL` (sans `VITE_`) resterait introuvable côté front. Ce préfixe est une protection : il évite d'exposer par accident des secrets serveur dans le code envoyé au navigateur. Ne mettez donc jamais de secret sensible dans une variable `VITE_`.

> 📝 **Exercice**
> Suivez le voyage d'un jeton après un `login` réussi. Dans quel ordre interviennent : `localStorage.setItem`, `setToken`, le `useEffect` à `[token]`, `fetchMe`, puis l'intercepteur de `client.js` ? Décrivez ce que fait chaque étape.

### ✅ Ce qu'il faut retenir

- `main.jsx` est le **point d'entrée** : il monte l'application dans `#root`, importe les **CSS globaux** (Bootstrap, Leaflet, thème — l'ordre permet la surcharge) et emboîte `BrowserRouter > AuthProvider > App` (un composant n'accède qu'à ce que ses parents fournissent).
- `App.jsx` associe **URL → composant** avec `<Routes>`/`<Route>` ; `:id` est un **paramètre dynamique** ; `ProtectedRoute` enveloppe les pages **protégées**.
- Le **Context** (`AuthContext`) est une mémoire partagée qui évite le **prop drilling** ; `AuthProvider` dépose la valeur, `useAuth()` la lit partout.
- Le **localStorage** conserve le jeton à travers les rechargements ; `login`/`logout` le posent/retirent ; le `useEffect` à `[token]` charge le profil via `fetchMe`.
- `api/client.js` centralise axios avec un **`baseURL`** et un **intercepteur** qui colle le jeton à chaque requête, automatiquement.
- `ProtectedRoute` redirige vers `/login` sans jeton, sinon affiche `children` (la protection front est un confort, pas une vraie sécurité).
- `NavBar` fait du **rendu conditionnel** selon `token` ; on navigue avec `Link`/`NavLink`/`useNavigate`, jamais avec `<a>` interne.
- `import.meta.env.VITE_API_URL` est une variable d'environnement Vite (préfixe `VITE_` obligatoire) avec valeur de repli `http://localhost:8000`.

### 📝 Exercices de révision

1. Pourquoi `AuthProvider` est-il placé **à l'intérieur** de `BrowserRouter` dans `main.jsx` ? Que se passerait-il pour `NavBar` si l'ordre était inversé ?
2. Expliquez le **prop drilling** avec un exemple inventé à trois niveaux de composants, puis montrez comment le Context le supprime ici.
3. Dans `AuthContext.jsx`, à quoi sert la forme `useState(() => localStorage.getItem('token'))` ? Que se passerait-il, après un rechargement de page, si le jeton n'était stocké que dans l'état React et pas dans le localStorage ?
4. Décrivez précisément ce que fait l'**intercepteur** de `client.js` et nommez deux appels du projet qui en bénéficient sans s'occuper du jeton.
5. Quelle est la différence entre `Link`, `NavLink` et `useNavigate` ? Donnez un cas d'usage de chacun pris dans `NavBar.jsx`.
6. Une variable d'environnement nommée `API_URL` (sans préfixe) serait-elle lisible via `import.meta.env` côté navigateur avec Vite ? Justifiez, et expliquez l'intérêt de cette règle.


<div style="page-break-after: always;"></div>

## Module 16 — Les pages et composants métier

Jusqu'ici nous avons posé les fondations du frontend : React, les composants, l'état, le routeur, le contexte d'authentification. Dans ce module, on assemble tout cela pour construire les **vraies pages** de **CuisineEnsemble** : se connecter, s'inscrire, lister les repas, voir le détail d'un repas, en créer un, consulter un profil, discuter dans un chat, et noter ses convives. C'est ici que l'application prend vie.

On va prendre chaque écran un par un, lire son code réel, et comprendre **pourquoi** il est écrit ainsi. Rien de magique : à chaque fois, ce sont les mêmes briques (un état, un effet, un appel API, un peu d'affichage conditionnel) recombinées différemment.

### Login : un formulaire contrôlé

Une page de connexion, c'est un formulaire avec deux champs (email, mot de passe) et un bouton. Le mot important ici est **contrôlé** : la valeur affichée dans chaque champ est celle que React garde dans son état, pas celle que le navigateur gère tout seul.

> 💡 **Concept**
> Un champ « contrôlé », c'est comme un thermostat relié à un thermomètre. Le chiffre affiché vient toujours d'une seule source de vérité (l'état React). Si tu veux changer la température, tu passes par le thermostat ; l'affichage suit automatiquement. À l'inverse, un champ « non contrôlé » serait un vieux radiateur où la température réelle peut diverger de ce que tu crois.

Voici le cœur de `Login.jsx` :

```jsx
const { login } = useAuth()          // fonction de connexion fournie par le contexte
const navigate = useNavigate()       // pour rediriger après succès
const [email, setEmail] = useState('')
const [password, setPassword] = useState('')
const [error, setError] = useState(null)

const handleSubmit = async (e) => {
  e.preventDefault()                 // empêche le rechargement de la page
  setError(null)                     // on efface une éventuelle erreur précédente
  try {
    await login(email, password)     // appel réseau (peut échouer)
    navigate('/meals')               // succès → on va vers la liste des repas
  } catch (err) {
    setError(err.response?.data?.detail || 'Échec de la connexion')
  }
}
```

Décortiquons les lignes importantes.

`e.preventDefault()` : par défaut, soumettre un formulaire HTML **recharge la page**, ce qui ferait tout perdre. On annule ce comportement pour gérer l'envoi nous-mêmes.

`await login(...)` : `login` est `async` (appel réseau). `await` veut dire « attends la réponse avant de continuer ». Si l'appel réussit, on passe à `navigate('/meals')` ; sinon on saute dans le `catch`.

`err.response?.data?.detail` : la façon de lire le message d'erreur renvoyé par l'API. Le `?.` (« chaînage optionnel ») signifie « si cette partie existe, continue ; sinon, renvoie `undefined` sans planter ». Si le serveur n'a pas répondu (coupure réseau), `err.response` n'existe pas, et grâce au `?.` on évite un second bug. Le `|| 'Échec de la connexion'` fournit alors un message par défaut.

Côté affichage, chaque champ relie sa `value` à l'état et le met à jour à chaque frappe : `<input value={email} onChange={(e) => setEmail(e.target.value)} />`.

> ⚠️ **Piège courant**
> Oublier `e.preventDefault()` dans `handleSubmit`. Sans lui, le formulaire recharge la page, ton appel API est interrompu, et tu vois l'écran « clignoter » sans comprendre pourquoi. C'est le bug numéro un des débutants avec les formulaires React.

### Register : inscription puis connexion automatique

`Register.jsx` ressemble beaucoup à `Login.jsx`, avec un champ `nom` en plus. Sa particularité : après avoir créé le compte, il **connecte automatiquement** l'utilisateur. On ne veut pas obliger quelqu'un qui vient de s'inscrire à retaper son mot de passe.

```jsx
const handleSubmit = async (e) => {
  e.preventDefault()
  setError(null)
  try {
    await register({ nom, email, password })  // 1) crée le compte
    await login(email, password)              // 2) connecte automatiquement
    navigate('/meals')                        // 3) entre dans l'app
  } catch (err) {
    const detail = err.response?.data?.detail
    // Le détail peut être une chaîne (erreur métier) ou une liste (validation).
    setError(typeof detail === 'string' ? detail : 'Inscription impossible (vérifiez vos informations)')
  }
}
```

Deux `await` qui s'enchaînent : on attend la fin de l'inscription **avant** de tenter la connexion. Logique : on ne se connecte pas à un compte qui n'existe pas encore.

Le `typeof detail === 'string'` mérite une explication. L'API peut renvoyer deux formes d'erreur : une simple phrase (« email déjà utilisé ») ou une liste structurée quand un champ est invalide. Afficher une liste brute serait illisible. On vérifie donc : si c'est une chaîne, on l'affiche ; sinon, message générique propre.

> 💡 **Concept**
> Enchaîner `register` puis `login` est un exemple d'**orchestration** : on coordonne plusieurs actions pour offrir une expérience fluide. L'utilisateur clique une fois, l'application fait deux choses dans le bon ordre.

### MealList : charger, filtrer, compter

`MealList.jsx` affiche tous les repas sous forme de cartes. Trois idées s'y combinent : le **chargement** au montage, les **filtres**, et les **compteurs**.

Le chargement se fait dans un `useEffect` avec un tableau de dépendances vide `[]`, ce qui veut dire « exécute ceci une seule fois, quand la page apparaît » :

```jsx
useEffect(() => {
  api.get('/meals')
    .then((res) => setMeals(res.data))            // succès → on range les repas
    .catch(() => setError('Impossible de charger les repas.'))
    .finally(() => setLoading(false))             // dans tous les cas, on arrête le spinner
}, [])
```

Le `.finally()` s'exécute que l'appel réussisse ou échoue : c'est l'endroit idéal pour passer `loading` à `false` et masquer le « Chargement… ».

Les filtres sont déclarés comme une simple liste d'objets, chacun avec une fonction `match` qui dit « ce repas appartient-il à ce filtre ? » :

```jsx
const FILTRES = [
  { key: 'tous', label: 'Tous', match: () => true },
  { key: 'mes', label: 'Mes repas', match: (m) => m.est_cuisinier },
  { key: 'inscrit', label: 'Inscrit', match: (m) => m.est_inscrit },
  { key: 'dispo', label: 'Disponibles', match: (m) => !m.est_cuisinier && !m.est_inscrit && !m.complet },
]
```

Cette approche est élégante : pour filtrer, on cherche le filtre actif et on applique sa fonction `match` à la liste.

```jsx
const critere = FILTRES.find((f) => f.key === filtre).match
const visibles = meals.filter(critere)
```

Remarque les champs `est_cuisinier`, `est_inscrit`, `complet` : c'est **le serveur** qui les calcule pour l'utilisateur connecté et nous les envoie déjà prêts. Le frontend n'a plus qu'à lire des `true`/`false`.

Pour les compteurs des onglets, on utilise `useMemo` :

```jsx
const compte = useMemo(() => {
  const c = {}
  for (const f of FILTRES) c[f.key] = meals.filter(f.match).length
  return c
}, [meals])
```

> 💡 **Concept**
> `useMemo` mémorise un résultat coûteux et ne le recalcule que si ses dépendances changent. Ici, tant que `meals` ne change pas, les compteurs ne sont pas recalculés à chaque rendu. C'est comme noter le total d'un ticket de caisse une fois pour toutes au lieu de tout ré-additionner chaque fois qu'on regarde le ticket.

La page gère aussi deux **états vides** distincts : « aucun repas du tout » (on propose d'en créer un) et « aucun repas pour ce filtre » (message adapté au filtre choisi). Soigner les états vides, c'est ce qui sépare une appli amateur d'une appli professionnelle.

L'affichage des cartes se fait avec `.map`, qui transforme chaque repas en un bout de JSX. La `key` unique (`key={m.id}`) est indispensable pour que React suive efficacement chaque carte.

> ⚠️ **Piège courant**
> Oublier la `key` dans un `.map`. React affiche alors un avertissement et peut mélanger les éléments lors des mises à jour. La `key` doit être **stable et unique** : l'`id` de la base est parfait, l'index de la boucle est à éviter.

### MealDetail : tout dépend de qui regarde

`MealDetail.jsx` est la page la plus riche. Elle récupère l'`id` du repas dans l'URL, charge ses détails, puis affiche des boutons et des sections **différents selon qui regarde**.

```jsx
const { id } = useParams()           // l'id vient de l'URL /meals/:id
const load = useCallback(() => {
  api.get(`/meals/${id}`)
    .then((res) => setMeal(res.data))
    .catch(() => setError('Repas introuvable.'))
}, [id])
useEffect(() => { load() }, [load])
```

`useParams` lit la partie variable de l'URL définie par le routeur. `useCallback` enveloppe la fonction `load` pour qu'elle garde la **même identité** tant que `id` ne change pas ; on peut ainsi la mettre en dépendance de `useEffect` sans boucle infinie. On définit `load` comme fonction réutilisable car on la rappellera après chaque action (inscription, désinscription) pour rafraîchir l'écran.

Ensuite viennent les **booléens de situation** :

```jsx
const isCook = user && meal.cuisinier_id === user.id
const isRegistered = user && meal.convives.some((c) => c.id === user.id)
const isPast = new Date(meal.date_heure) < new Date()  // repas déjà passé ?
```

`isCook` : suis-je le cuisinier ? `isRegistered` : `some` parcourt la liste des convives et renvoie `true` dès qu'il en trouve un dont l'`id` est le mien. `isPast` : on compare la date du repas à « maintenant » (`new Date()` sans argument = l'instant présent).

Les actions rafraîchissent l'écran après succès :

```jsx
const handleRegister = async () => {
  setError(null)
  try { await api.post(`/meals/${id}/register`); load() }   // recharge après inscription
  catch (err) { setError(err.response?.data?.detail || 'Inscription impossible.') }
}
```

Et l'affichage devient **conditionnel**. Selon la situation, on montre un bouton différent :

```jsx
{isCook ? (
  <button className="btn btn-danger btn-sm" onClick={handleDelete}>Supprimer le repas</button>
) : isRegistered ? (
  <button className="btn btn-warning" onClick={handleUnregister}>Se désinscrire</button>
) : (
  <button onClick={handleRegister} disabled={meal.complet}>
    {meal.complet ? 'Repas complet' : "S'inscrire à ce repas"}
  </button>
)}
```

Le `disabled={meal.complet}` désactive le bouton quand il n'y a plus de place : impossible de cliquer, et le texte change pour l'expliquer.

Enfin, deux sections n'apparaissent que dans certaines conditions :

```jsx
{isPast && (isCook || isRegistered) && <RatingSection meal={meal} />}
{(isCook || isRegistered) && <Chat mealId={meal.id} />}
```

La notation n'a de sens **qu'après** le repas et **que** pour ses participants ; le chat est réservé aux participants. La syntaxe `condition && <Composant />` veut dire « si la condition est vraie, affiche le composant ; sinon, n'affiche rien ».

> 💡 **Concept**
> L'**affichage conditionnel** est le cœur d'une bonne interface : on ne montre à chacun que ce qui le concerne. Un cuisinier voit « Supprimer », un visiteur voit « S'inscrire ». C'est comme un menu de restaurant qui change selon que tu es client ou cuisinier en cuisine.

La page affiche aussi la **répartition des coûts** (contribution par convive, coût total) et la **liste des convives**, chacun accompagné de son `ReputationBadge`.

### MealCreate : un seul état pour tout le formulaire

Le formulaire de création a beaucoup de champs. Plutôt que dix `useState`, on range tout dans **un seul objet** d'état :

```jsx
const [form, setForm] = useState({
  titre: '', description: '', date_heure: '',
  latitude: null, longitude: null,
  prix_par_personne: '', nombre_max_convives: '',
  allergenes: '', regimes_compatibles: '',
})

// Fabrique un gestionnaire onChange pour n'importe quel champ.
const update = (champ) => (e) => setForm({ ...form, [champ]: e.target.value })
```

La ligne `update` est subtile : c'est une fonction qui **renvoie une fonction**. `update('titre')` produit un gestionnaire qui, quand on tape, recopie tout l'objet `form` (`...form`) et remplace **uniquement** le champ `titre`. Le `[champ]` entre crochets veut dire « la clé dont le nom est la valeur de la variable `champ` ». On évite ainsi d'écrire un gestionnaire séparé par champ.

Avant l'envoi, on transforme les listes saisies à la main :

```jsx
const toList = (texte) => {
  const items = texte.split(',').map((s) => s.trim()).filter(Boolean)
  return items.length ? items : null
}
```

`"gluten, lactose"` devient `["gluten", "lactose"]`. On découpe sur les virgules, on enlève les espaces (`trim`), on retire les morceaux vides (`filter(Boolean)`), et si rien ne reste on renvoie `null`.

On convertit aussi les nombres, car un champ de saisie renvoie toujours du **texte** : `parseFloat(form.prix_par_personne)` et `parseInt(form.nombre_max_convives, 10)`. On valide enfin que le lieu est défini, sinon on bloque l'envoi avec un message clair. Après le `POST`, on redirige vers le détail du nouveau repas.

> ⚠️ **Piège courant**
> Envoyer `prix_par_personne` sans conversion. Le serveur attend un nombre, mais l'`<input>` fournit la chaîne `"12.50"`. Sans `parseFloat`, la validation côté serveur échoue. Toujours convertir les champs numériques avant l'envoi.

### UserProfile, RatingSection, Chat, ReputationBadge

`UserProfile.jsx` affiche la **réputation** : `note_moyenne`, `nombre_avis`, et la liste des `avis_recus`. Quand `nombre_avis` vaut 0, on affiche « Pas encore d'avis » au lieu d'une note à zéro qui serait injuste.

`ReputationBadge.jsx` est un mini-composant **réutilisable**. On le pose partout où l'on cite un utilisateur : il appelle `/users/:id/reputation` et affiche un petit badge `★ 4.5 (3 avis)`, ou « Pas encore d'avis ». Réutiliser un composant ainsi, c'est écrire la logique une fois et l'employer dix fois.

`RatingSection.jsx` gère la notation après un repas. La règle métier est inversée selon le rôle : **le cuisinier note les convives**, **un convive note le cuisinier**.

```jsx
const isCook = user && meal.cuisinier_id === user.id
const cibles = isCook ? meal.convives : [meal.cuisinier]   // qui puis-je noter ?
// Personnes déjà notées (pour bloquer les doublons côté interface).
const dejaNotes = new Set(
  ratings.filter((r) => r.noteur.id === user?.id).map((r) => r.note.id),
)
```

Un `Set` est une collection de valeurs uniques avec une recherche très rapide (`dejaNotes.has(c.id)`). On l'utilise pour ne plus proposer de noter quelqu'un qu'on a déjà noté : on affiche alors « ✓ Vous avez déjà noté … ». Le formulaire envoie un `POST /meals/:id/ratings` avec la note et un commentaire optionnel.

Le composant `Chat.jsx`, qui fait dialoguer les participants en temps réel via WebSocket, mérite un traitement à part. Le voici en détail.

#### Le chat en temps réel côté frontend

Un appel API classique, c'est une question puis une réponse, et la connexion se ferme. Pour un chat, ça ne suffit pas : on veut **recevoir** les messages des autres sans rien demander. C'est le rôle du **WebSocket**, un tuyau qui reste ouvert dans les deux sens.

> 💡 **Concept**
> Une requête HTTP, c'est un courrier : tu écris, tu attends la réponse, c'est fini. Un WebSocket, c'est un appel téléphonique : la ligne reste ouverte, chacun peut parler quand il veut, jusqu'à ce qu'on raccroche.

D'abord, on **dérive** l'adresse du WebSocket depuis celle de l'API :

```jsx
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const WS_BASE = API_URL.replace(/^http/, 'ws')   // http→ws, https→wss
```

`replace(/^http/, 'ws')` remplace le `http` du début par `ws`. Comme `https` commence aussi par `http`, il devient `wss` (la version sécurisée). Astucieux et automatique.

Tout se passe dans un `useEffect` : charger l'historique, puis ouvrir la connexion.

```jsx
useEffect(() => {
  // 1) Historique via une route REST classique.
  api.get(`/meals/${mealId}/messages`).then((res) => setMessages(res.data)).catch(() => {})

  // 2) Ouverture du WebSocket (jeton transmis en paramètre d'URL).
  const ws = new WebSocket(`${WS_BASE}/ws/meals/${mealId}/chat?token=${token}`)
  wsRef.current = ws
  ws.onopen = () => setConnected(true)
  ws.onclose = () => setConnected(false)
  ws.onmessage = (event) => {
    const msg = JSON.parse(event.data)
    // Anti-doublon : on ignore un message déjà présent (même id).
    setMessages((prev) => (prev.some((m) => m.id === msg.id) ? prev : [...prev, msg]))
  }

  return () => ws.close()   // nettoyage : on raccroche en quittant la page
}, [mealId, token])
```

Le jeton (`token`) passe **dans l'URL** car un WebSocket ne permet pas d'ajouter facilement des en-têtes : c'est ainsi que le serveur sait qui se connecte. `onopen`/`onclose` mettent à jour un badge « En ligne / Hors ligne ». `onmessage` reçoit chaque message, le décode avec `JSON.parse`, et l'ajoute à la liste **sauf s'il est déjà là** (anti-doublon par `id`). Le `return () => ws.close()` est crucial : quand on quitte la page, on ferme proprement la connexion pour ne pas laisser de tuyaux ouverts.

L'envoi est volontairement simple :

```jsx
wsRef.current.send(JSON.stringify({ contenu }))
// On n'ajoute PAS le message localement : il reviendra par la diffusion serveur.
```

On envoie le message au serveur, et on **n'affiche rien tout de suite**. Le serveur le rediffusera à tout le monde, y compris à nous, et c'est `onmessage` qui l'affichera. Résultat : tous les participants voient exactement la même chose, dans le même ordre.

Enfin, le défilement automatique vers le dernier message :

```jsx
useEffect(() => {
  bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
}, [messages])
```

À chaque nouveau message, on fait défiler en douceur jusqu'à un repère vide `<div ref={bottomRef} />` placé tout en bas. L'utilisateur voit toujours le message le plus récent.

> ⚠️ **Piège courant**
> Oublier `ws.close()` dans le nettoyage du `useEffect`. À chaque visite de la page, une nouvelle connexion s'ouvrirait sans fermer les précédentes : on accumulerait des connexions fantômes, et le même message s'afficherait plusieurs fois.

### ✅ Ce qu'il faut retenir

- Un **formulaire contrôlé** relie chaque champ à un état React ; `e.preventDefault()` empêche le rechargement de la page lors de l'envoi.
- On lit les erreurs serveur avec `err.response?.data?.detail` et le chaînage optionnel `?.` pour ne pas planter quand une partie manque.
- `Register` **enchaîne** inscription puis connexion automatique pour une expérience fluide.
- `MealList` charge dans un `useEffect([])`, filtre via des fonctions `match`, et compte avec `useMemo` ; on soigne les **états vides**.
- `MealDetail` calcule des booléens de situation (`isCook`, `isRegistered`, `isPast`) et fait de l'**affichage conditionnel** : chacun voit ce qui le concerne.
- `MealCreate` range tout le formulaire dans un seul objet, met à jour avec `update(champ)`, et **convertit** les nombres et listes avant l'envoi.
- Le **Chat** ouvre un WebSocket (avec jeton dans l'URL), évite les doublons par `id`, fait défiler automatiquement, et **ferme** la connexion au démontage.
- `ReputationBadge` est un composant **réutilisable** ; `RatingSection` choisit les cibles selon le rôle et bloque les doublons avec un `Set`.

### 📝 Exercices de révision

> 📝 **Exercice 1**
> Dans `Login.jsx`, explique avec tes propres mots ce qui se passerait si on retirait `e.preventDefault()` de `handleSubmit`. Pourquoi la redirection `navigate('/meals')` ne fonctionnerait-elle plus correctement ?

> 📝 **Exercice 2**
> Dans `MealList.jsx`, on souhaite ajouter un filtre « Complets » qui montre uniquement les repas pleins. Écris l'objet à ajouter dans le tableau `FILTRES` (clé, libellé, fonction `match`).

> 📝 **Exercice 3**
> Dans `MealDetail.jsx`, on lit `const isRegistered = user && meal.convives.some((c) => c.id === user.id)`. Explique le rôle de `some` et pourquoi le `user &&` au début est important (que se passerait-il sans lui si l'utilisateur n'était pas connecté ?).

> 📝 **Exercice 4**
> Dans `MealCreate.jsx`, la fonction `update` s'écrit `(champ) => (e) => setForm({ ...form, [champ]: e.target.value })`. Décompose-la : que renvoie `update('titre')` ? À quoi sert le `...form` ? À quoi servent les crochets dans `[champ]` ?

> 📝 **Exercice 5**
> Dans `Chat.jsx`, le commentaire dit qu'on n'ajoute pas le message localement après l'envoi. Quel avantage cela apporte-t-il pour la cohérence entre tous les participants ? Que risquerait-on à l'ajouter quand même tout de suite ?


<div style="page-break-after: always;"></div>

## Module 17 — Cartes interactives : Leaflet, géolocalisation et géocodage

Dans **CuisineEnsemble**, un repas a un lieu. Et un lieu, ça se montre sur une **carte**. Quand Awa cherche un repas près de chez elle, elle veut voir des petits marqueurs sur un plan, pas une liste d'adresses. Quand un cuisinier crée un repas, il veut pouvoir cliquer sur la carte pour dire « c'est ici ».

Ce module explique comment afficher des cartes dans une application web avec **Leaflet**, comment placer des marqueurs, comment demander la position de l'utilisateur (**géolocalisation**), et comment transformer une adresse en coordonnées (**géocodage**). On part de zéro : on ne suppose rien de connu sur les cartes numériques.

### Latitude, longitude : adresser n'importe quel point de la Terre

Avant les cartes, parlons coordonnées. Pour situer un point sur la planète, on utilise deux nombres : la **latitude** (position nord-sud) et la **longitude** (position est-ouest). Paris, par exemple, c'est environ latitude `48.8566` et longitude `2.3522`.

> 💡 **Concept**
> La latitude et la longitude, c'est comme les numéros de ligne et de colonne d'un immense damier posé sur la Terre. Avec ces deux chiffres, on désigne un point unique, n'importe où dans le monde, sans ambiguïté. Une adresse postale, elle, dépend de la langue et du pays ; des coordonnées, non.

Dans tout ce module, un lieu sera donc toujours un couple `[latitude, longitude]`. C'est ce que Leaflet attend, c'est ce qu'on range dans la base, c'est ce que la géolocalisation et le géocodage nous renvoient.

### Leaflet et React-Leaflet : afficher une carte

**Leaflet** est une bibliothèque qui dessine des cartes interactives (qu'on peut déplacer, zoomer) dans une page web. **React-Leaflet** est son habillage pour React : il transforme les concepts de Leaflet en **composants** React faciles à utiliser (`<MapContainer>`, `<TileLayer>`, `<Marker>`, `<Popup>`).

Mais une carte, c'est quoi concrètement ? C'est une grille d'images. Le monde est découpé en petits carrés appelés **tuiles** (*tiles*), et la carte assemble les bonnes tuiles selon l'endroit et le niveau de zoom. Quand tu déplaces la carte, Leaflet télécharge les nouvelles tuiles.

D'où viennent ces tuiles ? D'un **fournisseur de fond de carte**. Nous utilisons **OpenStreetMap**, une carte du monde construite par une communauté, **gratuite et sans clé d'API**. C'est important : des services comme Google Maps demandent une clé et facturent ; OpenStreetMap, non.

> 💡 **Concept**
> Une carte numérique, c'est comme un puzzle d'images qui se reconstruit en permanence. Tu ne vois jamais tout le puzzle d'un coup : Leaflet ne charge que les pièces (les tuiles) de la zone que tu regardes, à la résolution du zoom courant. C'est pour ça que c'est rapide même pour une carte du monde entier.

### MapPage : une carte avec un marqueur par repas

`MapPage.jsx` affiche tous les repas sur une carte. Regardons l'assemblage des composants :

```jsx
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import '../leafletIcons.js'   // correctif des icônes (voir plus bas)

const DEFAULT_CENTER = [48.8566, 2.3522]   // Paris, position de repli

<MapContainer center={center} zoom={13} style={{ height: '70vh', width: '100%' }}>
  {/* Fond de carte OpenStreetMap (gratuit, sans clé). */}
  <TileLayer
    attribution='&copy; OpenStreetMap'
    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
  />
  {meals.map((m) => (
    <Marker key={m.id} position={[m.latitude, m.longitude]}>
      <Popup>
        <strong>{m.titre}</strong><br />
        {m.prix_par_personne} € / personne<br />
        <Link to={`/meals/${m.id}`}>Voir le détail →</Link>
      </Popup>
    </Marker>
  ))}
</MapContainer>
```

Détaillons chaque composant.

`<MapContainer center={center} zoom={13} style={...}>` crée la carte. `center` est le point sur lequel elle s'ouvre, `zoom` est le niveau de détail (plus le nombre est grand, plus on est rapproché). **Le `style` avec une hauteur est obligatoire** : sans hauteur explicite, la carte serait invisible (hauteur zéro).

`<TileLayer url="...{s}...{z}/{x}/{y}.png" />` est le fond de carte. Les accolades `{z}`, `{x}`, `{y}` sont des emplacements que Leaflet remplace pour chaque tuile : `{z}` le zoom, `{x}` et `{y}` la position de la tuile. Le `{s}` répartit les requêtes sur plusieurs serveurs d'OpenStreetMap. L'`attribution` affiche le crédit obligatoire « © OpenStreetMap » en bas de la carte.

`<Marker position={[lat, lon]}>` pose une épingle. On en crée un par repas avec `.map`, chacun avec sa `key` unique. À l'intérieur, `<Popup>` est la bulle qui s'ouvre **au clic** sur le marqueur, avec le titre, le prix et un lien vers le détail.

> ⚠️ **Piège courant**
> Oublier de donner une **hauteur** au `<MapContainer>`. La carte est alors là, mais haute de zéro pixel : on ne voit rien. Toujours un `style={{ height: '...' }}` (ici `70vh`, soit 70 % de la hauteur de l'écran).

### La géolocalisation : centrer sur l'utilisateur

Idéalement, la carte s'ouvre sur la position de l'utilisateur. Le navigateur sait la fournir via `navigator.geolocation`, mais **avec sa permission** : une fenêtre lui demande l'autorisation. S'il refuse, ou si ça échoue, on se rabat sur Paris.

```jsx
useEffect(() => {
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      (pos) => { setCenter([pos.coords.latitude, pos.coords.longitude]); setReady(true) },
      () => setReady(true),          // refus ou erreur → on garde la position par défaut
      { timeout: 5000 },             // on n'attend pas plus de 5 secondes
    )
  } else {
    setReady(true)                   // navigateur sans géolocalisation
  }
}, [])

if (!ready) return <p>Localisation en cours…</p>
```

`getCurrentPosition` prend **trois arguments** : une fonction si ça réussit (on récupère `pos.coords.latitude/longitude`), une fonction si ça échoue (on garde Paris), et des options (ici un `timeout` de 5 secondes pour ne pas attendre indéfiniment).

Le drapeau `ready` est important. Tant que la géolocalisation n'a pas répondu, on affiche « Localisation en cours… » et on **n'affiche pas encore la carte**. Pourquoi ? Parce qu'un `<MapContainer>` mémorise son `center` à sa création. Si on l'affichait avant la réponse, il s'ouvrirait sur Paris et **ne se recentrerait pas** quand la vraie position arriverait.

> 💡 **Concept**
> La géolocalisation, c'est comme demander à quelqu'un « où es-tu ? ». Tu ne peux pas l'exiger : la personne (l'utilisateur) doit accepter de répondre, et parfois elle met du temps ou refuse. On prévoit donc toujours un plan B (la position par défaut) et un message d'attente.

> ⚠️ **Piège courant**
> Croire que la géolocalisation marche partout. Elle exige une autorisation, fonctionne mieux en HTTPS, et peut échouer (refus, pas de GPS, délai dépassé). Ne jamais supposer qu'on aura la position : toujours gérer le cas d'échec, comme le fait `() => setReady(true)`.

### Le géocodage : de l'adresse aux coordonnées

Quand un cuisinier crée un repas, lui demander des coordonnées serait absurde : personne ne connaît sa latitude. On veut qu'il tape une **adresse** (« 10 rue de Rivoli, Paris ») et qu'on la transforme en coordonnées. Cette transformation s'appelle le **géocodage**.

L'inverse — partir de coordonnées pour retrouver une adresse lisible — s'appelle le **géocodage inverse**. On l'utilise quand l'utilisateur **clique** sur la carte : on connaît le point, on veut lui montrer l'adresse correspondante.

Pour les deux, on utilise **Nominatim**, le service de géocodage d'OpenStreetMap, lui aussi gratuit et sans clé.

> 💡 **Concept**
> Le géocodage, c'est un traducteur entre deux langages d'adresse. Les humains parlent en « rue, ville » ; les ordinateurs et les cartes parlent en « latitude, longitude ». Nominatim fait l'interprète dans les deux sens.

### LocationPicker : choisir un lieu par adresse ou par clic

`LocationPicker.jsx` est le sélecteur de lieu du formulaire de création. Il propose **deux façons** de définir le point : taper une adresse, ou cliquer sur la carte. Dans les deux cas, il **remonte** le résultat au composant parent (`MealCreate`) via une fonction `onChange(lat, lon)`.

Voici le géocodage direct (adresse → coordonnées) :

```jsx
const search = async () => {
  if (!address.trim()) return
  try {
    const url = `https://nominatim.openstreetmap.org/search?format=json&limit=1&q=${encodeURIComponent(address)}`
    const res = await fetch(url, { headers: { 'Accept-Language': 'fr' } })
    const data = await res.json()
    if (!data.length) { setError('Adresse introuvable.'); return }
    onChange(parseFloat(data[0].lat), parseFloat(data[0].lon))   // on remonte au parent
  } catch {
    setError('Erreur lors de la recherche d\'adresse.')
  }
}
```

On construit une URL avec l'adresse en paramètre `q`. `encodeURIComponent(address)` est essentiel : il encode les espaces et caractères spéciaux pour qu'ils tiennent dans une URL valide (« rue de Rivoli » devient `rue%20de%20Rivoli`). `format=json` demande une réponse JSON, `limit=1` ne garde que le meilleur résultat. On lit `data[0].lat` et `data[0].lon`, on les convertit en nombres avec `parseFloat`, et on les transmet au parent.

Le géocodage inverse (clic → adresse) est symétrique :

```jsx
const handlePick = async (la, lo) => {
  onChange(la, lo)   // on pose le point tout de suite
  try {
    const url = `https://nominatim.openstreetmap.org/reverse?format=json&lat=${la}&lon=${lo}`
    const res = await fetch(url, { headers: { 'Accept-Language': 'fr' } })
    const data = await res.json()
    if (data.display_name) setAddress(data.display_name)   // on affiche l'adresse trouvée
  } catch {
    /* on ignore : le point est posé même sans adresse retrouvée */
  }
}
```

Remarque l'ordre : on appelle `onChange(la, lo)` **immédiatement** pour poser le point, puis on cherche l'adresse en bonus. Si le géocodage inverse échoue, ce n'est pas grave : le lieu est déjà défini par ses coordonnées.

#### Deux sous-composants : ClickHandler et Recenter

Pour réagir aux clics et recentrer la carte, React-Leaflet fournit des **hooks** spéciaux, utilisables uniquement **à l'intérieur** d'un `<MapContainer>`. On les enferme donc dans de petits sous-composants qui ne dessinent rien (`return null`).

```jsx
// Capte les clics sur la carte.
function ClickHandler({ onPick }) {
  useMapEvents({ click(e) { onPick(e.latlng.lat, e.latlng.lng) } })
  return null
}

// Recentre la carte quand la position change (après une recherche d'adresse).
function Recenter({ position }) {
  const map = useMap()
  useEffect(() => { if (position) map.setView(position, 15) }, [position, map])
  return null
}
```

`useMapEvents` écoute les événements de la carte ; ici, à chaque `click`, on récupère le point cliqué dans `e.latlng` et on le transmet via `onPick`. `useMap` donne accès à l'objet carte lui-même : `Recenter` l'utilise pour appeler `map.setView(...)` et déplacer la vue quand une nouvelle adresse est trouvée.

> 💡 **Concept**
> Pourquoi des composants qui « ne dessinent rien » (`return null`) ? Parce que les hooks de React-Leaflet doivent vivre **dans** la carte pour pouvoir lui parler. On crée donc des composants invisibles dont le seul rôle est de **brancher du comportement** sur la carte. C'est comme un capteur posé dans une pièce : on ne le voit pas, mais il agit.

> ⚠️ **Piège courant**
> Appeler `useMap` ou `useMapEvents` en dehors d'un `<MapContainer>`. Ces hooks n'ont alors aucune carte à qui parler et provoquent une erreur. Ils doivent toujours être placés **à l'intérieur** de la carte, via un sous-composant comme `ClickHandler` ou `Recenter`.

### leafletIcons.js : réparer les marqueurs avec Vite

Il reste un détail surprenant. Leaflet va chercher les images de ses marqueurs (l'épingle bleue et son ombre) à des chemins fixes. Mais quand on construit l'application avec un **bundler** comme Vite, ces images sont déplacées et renommées, et Leaflet ne les retrouve plus : les marqueurs apparaissent cassés ou invisibles.

La solution, écrite une fois dans `leafletIcons.js`, consiste à **importer** explicitement les images et à dire à Leaflet de les utiliser :

```jsx
import L from 'leaflet'
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'

delete L.Icon.Default.prototype._getIconUrl   // on désactive la recherche automatique défaillante
L.Icon.Default.mergeOptions({
  iconRetinaUrl: markerIcon2x,
  iconUrl: markerIcon,
  shadowUrl: markerShadow,
})
```

En important les images, on laisse Vite leur attribuer la bonne adresse finale, puis on remplit `L.Icon.Default` avec ces adresses. Le `delete ..._getIconUrl` supprime l'ancien mécanisme cassé. Ce fichier s'importe une seule fois là où l'on a des cartes (`import '../leafletIcons.js'` dans `MapPage` et `LocationPicker`).

> ⚠️ **Piège courant**
> Voir ses marqueurs disparaître après le build et ne pas comprendre pourquoi. La cause est presque toujours ce problème d'icônes Leaflet avec un bundler. Le correctif de `leafletIcons.js` est un grand classique à connaître.

### ✅ Ce qu'il faut retenir

- Un lieu se représente par un couple **`[latitude, longitude]`**, compréhensible partout dans le monde.
- **Leaflet** (via **React-Leaflet**) affiche des cartes faites de **tuiles** ; **OpenStreetMap** fournit ces tuiles gratuitement et sans clé d'API.
- Un `<MapContainer>` a besoin d'une **hauteur** explicite ; `<TileLayer>` charge le fond, `<Marker>`/`<Popup>` placent les épingles et leurs bulles.
- La **géolocalisation** (`navigator.geolocation`) demande l'accord de l'utilisateur ; on prévoit toujours une **position par défaut** et un état d'attente.
- Le **géocodage** transforme une adresse en coordonnées ; le **géocodage inverse** fait le contraire. **Nominatim** (OpenStreetMap) s'en charge gratuitement.
- `LocationPicker` permet de choisir un lieu par adresse ou par clic, et **remonte** le résultat au parent via `onChange(lat, lon)`.
- `useMapEvents` et `useMap` doivent vivre **dans** la carte, d'où les sous-composants `ClickHandler` et `Recenter` qui renvoient `null`.
- `leafletIcons.js` corrige l'affichage des marqueurs quand on utilise un **bundler** comme Vite.

### 📝 Exercices de révision

> 📝 **Exercice 1**
> Explique avec tes mots la différence entre `latitude` et `longitude`, et pourquoi des coordonnées sont plus universelles qu'une adresse postale.

> 📝 **Exercice 2**
> Dans `MapPage.jsx`, à quoi servent `{z}`, `{x}`, `{y}` et `{s}` dans l'URL du `<TileLayer>` ? Pourquoi dit-on que la carte est faite de « tuiles » ?

> 📝 **Exercice 3**
> Dans `MapPage.jsx`, on attend `ready` avant d'afficher la carte. Que verrait l'utilisateur si on affichait la carte immédiatement, avant la réponse de la géolocalisation ? Pourquoi ne se recentrerait-elle pas ?

> 📝 **Exercice 4**
> Dans `LocationPicker.jsx`, explique le rôle de `encodeURIComponent(address)` dans l'URL de recherche. Que se passerait-il si l'adresse contenait des espaces et qu'on ne l'encodait pas ?

> 📝 **Exercice 5**
> Pourquoi les composants `ClickHandler` et `Recenter` renvoient-ils `null` ? Que se passerait-il si on appelait `useMap()` directement dans `MealCreate`, en dehors du `<MapContainer>` ?


<div style="page-break-after: always;"></div>

## Module 18 — Vite et la PWA (application installable)

Tout au long de **CuisineEnsemble**, on a écrit du code React : des composants, des `import`, du JSX, des fichiers `.jsx`. Mais le navigateur, lui, ne comprend ni le JSX ni les `import` modernes tels qu'on les écrit. Quelque chose doit faire le pont entre notre code confortable et ce que le navigateur sait exécuter. Ce quelque chose, c'est **Vite**.

Et puis il y a un rêve : que **CuisineEnsemble** s'installe sur le téléphone d'Awa comme une vraie application, avec son icône sur l'écran d'accueil, qui s'ouvre en plein écran. C'est possible **sans** passer par les magasins d'applications, grâce à la technologie **PWA**. Ce module explique les deux : Vite, l'outil de développement et de construction ; et la PWA, l'application web installable.

### Le rôle d'un « bundler »

Notre projet est fait de **dizaines de fichiers** : un par composant, un par page, plus les bibliothèques (React, Leaflet…). Si le navigateur devait télécharger chaque fichier un par un, ce serait lent. De plus, le JSX et certaines syntaxes modernes ne sont pas compris directement par tous les navigateurs.

Un **bundler** (« empaqueteur ») résout les deux problèmes : il **transforme** le code moderne en code que tout navigateur comprend, puis il **rassemble** tous les fichiers en un petit nombre de fichiers optimisés.

> 💡 **Concept**
> Un bundler, c'est comme un traiteur qui prépare un buffet. Toi, en cuisine, tu travailles avec plein d'ingrédients séparés (tes fichiers). Le traiteur cuisine tout, range le résultat dans quelques plats bien présentés (les fichiers optimisés), et c'est ça qu'on sert aux invités (le navigateur). Les invités n'ont pas à connaître tes ingrédients de départ.

### Vite : le serveur de développement et la construction

**Vite** est un bundler moderne qui joue deux rôles très différents.

Pendant le **développement**, Vite lance un **serveur local** avec **rechargement instantané** : tu modifies un fichier, tu sauvegardes, et la page se met à jour dans le navigateur en une fraction de seconde, sans tout recharger. C'est ce qu'on appelle le *Hot Module Replacement*. On le démarre avec `npm run dev`.

Pour la **mise en production**, Vite fait un **build** : il transforme et optimise tout le projet (il minimise les fichiers, supprime le code inutile, découpe intelligemment) pour produire un dossier prêt à être déployé. On le lance avec `npm run build`.

> 💡 **Concept**
> Pense à un plat. `npm run dev`, c'est cuisiner chez toi en goûtant au fur et à mesure : rapide, modifiable à chaque instant. `npm run build`, c'est dresser le plat final pour le service : optimisé, fini, prêt à être servi à des centaines de clients.

Voici trois commandes à connaître :

- **`npm run dev`** : démarre le serveur de développement (rechargement instantané) pendant qu'on code.
- **`npm run build`** : construit la version optimisée pour la production.
- **`npm run preview`** : lance un petit serveur qui montre **le résultat du build**, pour vérifier en local que la version de production fonctionne avant de la déployer.

> ⚠️ **Piège courant**
> Confondre `npm run dev` et `npm run preview`. `dev` sert le code en cours d'écriture avec rechargement instantané. `preview` sert le résultat figé de `npm run build`. Si tu modifies un fichier pendant un `preview`, rien ne bouge : c'est normal, `preview` ne montre que ce qui a été construit.

### Lire vite.config.js

Le fichier `vite.config.js` configure Vite. Regardons sa structure générale :

```jsx
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    react(),        // comprend le JSX et active le rechargement instantané pour React
    VitePWA({ /* ... configuration PWA, voir plus bas ... */ }),
  ],
  server: {
    host: true,                 // accessible depuis d'autres appareils du réseau (utile pour tester sur mobile)
    port: 5173,                 // le serveur de dev écoute sur ce port
    watch: { usePolling: true } // surveille les fichiers par sondage (utile dans certains environnements)
  },
})
```

Un **plugin** est un module qui ajoute une capacité à Vite. Ici, `react()` apprend à Vite à gérer le JSX et le rechargement à chaud pour React. `VitePWA(...)` transforme l'application en PWA (on y vient).

Dans `server`, `host: true` est précieux : il rend le serveur accessible depuis d'autres appareils du même réseau Wi-Fi. C'est ce qui permet d'ouvrir **CuisineEnsemble** sur ton vrai téléphone pour tester l'application en conditions réelles. `usePolling: true` demande à Vite de vérifier régulièrement si les fichiers ont changé, ce qui est nécessaire dans certains environnements (machines virtuelles, conteneurs) où la détection automatique ne marche pas.

### Qu'est-ce qu'une PWA ?

**PWA** signifie *Progressive Web App* : une application web qui peut se comporter comme une application installée. Concrètement, une PWA peut :

- être **installée** sur l'écran d'accueil d'un téléphone ou d'un ordinateur, avec sa propre icône ;
- s'ouvrir en **plein écran**, sans la barre d'adresse du navigateur (mode *standalone*) ;
- continuer à fonctionner en partie **hors ligne**, grâce à un service worker.

Le tout **sans passer par un magasin d'applications** : pas d'App Store, pas de Play Store. C'est juste un site web, mais qui a appris à s'installer.

> 💡 **Concept**
> Une PWA, c'est un site web qui a mis un costume d'application. De l'extérieur, sur le téléphone d'Awa, ça ressemble à une vraie appli : une icône, un lancement en plein écran. À l'intérieur, c'est toujours le site web qu'on a développé. Pas besoin de tout réécrire pour iOS et Android séparément.

Deux pièces rendent cela possible : le **manifeste** et le **service worker**.

### Le manifeste : la carte d'identité de l'application

Le **manifeste** est une fiche qui décrit l'application au système d'exploitation : son nom, son icône, sa couleur, comment elle doit s'ouvrir. C'est grâce à lui que le téléphone sait quoi afficher quand on installe l'application.

Dans `vite.config.js`, le plugin `VitePWA` génère ce manifeste à partir de la configuration qu'on lui donne :

```jsx
VitePWA({
  registerType: 'autoUpdate',   // le service worker se met à jour tout seul
  manifest: {
    name: 'CuisineEnsemble',        // nom complet, affiché à l'installation
    short_name: 'Cuisine',          // nom court, sous l'icône (peu de place)
    description: 'Plateforme de repas partagés de quartier',
    lang: 'fr',
    theme_color: '#fd7e14',         // couleur de l'app (barre système, etc.)
    background_color: '#ffffff',    // fond de l'écran de démarrage
    display: 'standalone',          // s'ouvre comme une vraie app, sans barre d'URL
    start_url: '/',                 // page d'entrée au lancement
    icons: [
      { src: 'pwa-192x192.png', sizes: '192x192', type: 'image/png' },
      { src: 'pwa-512x512.png', sizes: '512x512', type: 'image/png' },
      // "maskable" : icône adaptable aux formes d'icônes d'Android.
      { src: 'pwa-512x512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
    ],
  },
  devOptions: { enabled: true },   // active la PWA même en développement
})
```

Détaillons les champs importants.

`name` et `short_name` : le nom complet (« CuisineEnsemble ») s'affiche pendant l'installation ; le nom court (« Cuisine ») apparaît sous l'icône sur l'écran d'accueil, où la place est comptée.

`theme_color: '#fd7e14'` : c'est la couleur **thème** de l'application, ici un orange. Le système l'utilise pour teinter des éléments comme la barre système quand l'application est ouverte. Elle donne une identité visuelle cohérente.

`display: 'standalone'` : c'est le réglage clé. **Standalone** veut dire « autonome » : l'application s'ouvre dans sa propre fenêtre, **sans la barre d'adresse** ni les boutons du navigateur. Pour l'utilisateur, c'est indiscernable d'une application native. D'autres valeurs existent (`browser` garderait l'apparence d'un onglet de navigateur), mais `standalone` est celle qui donne l'effet « vraie appli ».

`start_url: '/'` : la page sur laquelle l'application s'ouvre quand on la lance depuis l'icône.

> 💡 **Concept**
> Le manifeste, c'est la **carte d'identité** de l'application. Quand quelqu'un installe **CuisineEnsemble**, le téléphone lit cette carte pour savoir comment l'appeler, quelle icône poser, de quelle couleur la peindre et comment l'ouvrir. Sans manifeste, pas d'installation possible.

### Les icônes et le format « maskable »

Une application a besoin d'icônes de plusieurs tailles selon l'appareil. On en fournit ici en `192x192` et `512x512` pixels. Pourquoi plusieurs tailles ? Pour que l'icône reste nette aussi bien sur un petit écran que sur un grand, sans être étirée.

Le troisième élément de la liste porte `purpose: 'maskable'`. C'est une icône **adaptable** : Android découpe les icônes selon des formes variables (cercle, carré arrondi, goutte…) qui changent d'un téléphone à l'autre. Une icône `maskable` est conçue avec une marge de sécurité autour du dessin, de sorte qu'elle reste belle quelle que soit la forme de découpe appliquée.

> ⚠️ **Piège courant**
> Fournir une seule icône carrée et s'attendre à ce qu'elle soit parfaite partout. Sur Android, sans version `maskable`, le système peut rogner les bords de ton dessin et couper une partie du logo. D'où l'icône dédiée avec `purpose: 'maskable'`.

### Le service worker

La seconde pièce d'une PWA est le **service worker** : un petit programme qui tourne **en arrière-plan**, séparé de la page. Il s'intercale entre l'application et le réseau, ce qui lui permet de **mettre en cache** des fichiers et de servir l'application même quand la connexion est mauvaise ou absente.

Bonne nouvelle : on n'a presque rien à écrire. Le plugin `VitePWA` **génère** le service worker et **injecte automatiquement** son enregistrement. Deux réglages le pilotent dans notre configuration :

`registerType: 'autoUpdate'` : le service worker se **met à jour tout seul** quand une nouvelle version de l'application est disponible. L'utilisateur reçoit les nouveautés sans rien faire.

`devOptions: { enabled: true }` : par défaut, la PWA n'est active qu'en production. Ce réglage l'active **aussi en développement**, ce qui permet de vérifier l'installabilité avec `npm run dev` sans devoir faire un build complet à chaque essai.

> 💡 **Concept**
> Le service worker, c'est comme un majordome posté à la porte de l'application. Quand l'application demande un fichier, le majordome décide : « je l'ai déjà rangé dans le placard, je te le donne tout de suite » (le cache) ou « je vais le chercher sur le réseau ». C'est lui qui permet de fonctionner même quand le réseau fait défaut.

> ⚠️ **Piège courant**
> Modifier l'application et ne pas voir ses changements à cause du cache du service worker. Comme il sert parfois d'anciennes versions depuis le cache, on peut croire que son code « ne se met pas à jour ». Le réglage `autoUpdate` aide, mais en cas de doute il faut recharger en vidant le cache, ou désinscrire le service worker dans les outils du navigateur.

### Installer l'application : le parcours utilisateur

Quand tous ces éléments sont en place (manifeste valide, service worker, servi en HTTPS ou en local), le navigateur propose **lui-même** d'installer l'application. Sur mobile, c'est l'option « Ajouter à l'écran d'accueil » ; sur ordinateur, une petite icône d'installation apparaît dans la barre d'adresse.

Une fois installée, **CuisineEnsemble** se lance depuis son icône, s'ouvre en plein écran grâce à `display: 'standalone'`, affiche son nom court « Cuisine » et son orange `theme_color`. L'utilisateur a, à toutes fins pratiques, une application mobile — sans qu'on ait écrit la moindre ligne de code spécifique à iOS ou Android.

Pourquoi cette approche est-elle intéressante pour un projet comme le nôtre ? Parce qu'on **écrit une seule fois** et qu'on touche tout le monde : ordinateur, Android, iPhone, le même code. Pas de double développement, pas de validation par un magasin, pas de délai de publication. On corrige un bug, on déploie, et grâce au `registerType: 'autoUpdate'` les utilisateurs reçoivent la correction automatiquement à la prochaine ouverture. C'est un compromis : une PWA n'accède pas à toutes les fonctions d'un téléphone aussi profondément qu'une application native, mais pour partager des repas de quartier, elle fait parfaitement le travail tout en restant simple à maintenir.

> 💡 **Concept**
> « Une seule base de code pour toutes les plateformes » est le grand argument de la PWA. C'est comme une recette unique qui se sert aussi bien dans une assiette que dans une boîte à emporter : le plat ne change pas, seul l'emballage s'adapte au contexte (navigateur, écran d'accueil, plein écran).

### ✅ Ce qu'il faut retenir

- Un **bundler** transforme le code moderne (JSX, `import`) en code compris par le navigateur et **rassemble** les fichiers en quelques fichiers optimisés.
- **Vite** sert au développement avec **rechargement instantané** (`npm run dev`), construit la version de production (`npm run build`) et la prévisualise (`npm run preview`).
- `vite.config.js` se configure avec des **plugins** : `react()` pour le JSX, `VitePWA(...)` pour la PWA ; `server.host: true` permet de tester sur un vrai téléphone du réseau.
- Une **PWA** est une application web **installable**, ouvrable en plein écran, sans magasin d'applications.
- Le **manifeste** est la carte d'identité de l'app : `name`/`short_name`, `theme_color`, `display: 'standalone'`, `start_url` et les **icônes**.
- L'icône **`maskable`** s'adapte aux formes d'icônes d'Android grâce à une marge de sécurité.
- Le **service worker**, généré par `VitePWA`, met en cache et permet le fonctionnement hors ligne ; `registerType: 'autoUpdate'` le met à jour tout seul, `devOptions.enabled` l'active en développement.

### 📝 Exercices de révision

> 📝 **Exercice 1**
> Explique avec tes propres mots ce qu'est un « bundler » et pourquoi le navigateur ne peut pas exécuter directement nos fichiers `.jsx`.

> 📝 **Exercice 2**
> Quelle est la différence entre `npm run dev`, `npm run build` et `npm run preview` ? Dans quel cas utilises-tu chacune ?

> 📝 **Exercice 3**
> Dans le manifeste, à quoi servent `name` et `short_name` ? Pourquoi en a-t-on deux différents au lieu d'un seul ?

> 📝 **Exercice 4**
> Que fait précisément `display: 'standalone'` ? Décris ce que verrait l'utilisateur si on mettait `display: 'browser'` à la place.

> 📝 **Exercice 5**
> Pourquoi la liste `icons` contient-elle une entrée avec `purpose: 'maskable'` ? Quel problème cela évite-t-il sur les téléphones Android ?


<div style="page-break-after: always;"></div>

# Partie V — Industrialisation



<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

# Partie VI — Synthèse



<div style="page-break-after: always;"></div>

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


<div style="page-break-after: always;"></div>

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
