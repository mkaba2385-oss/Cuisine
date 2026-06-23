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
