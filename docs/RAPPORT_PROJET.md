---
title: "CuisineEnsemble — Rapport de projet (v2)"
author: "Moussa Kaba"
date: "Juin 2026"
---

# CuisineEnsemble

**Plateforme web et mobile (PWA) de repas partagés de quartier**

*Rapport de projet — version 2*

- **Auteur :** Moussa Kaba
- **Formation :** Projet de certification — niveau B1 → B3
- **Établissement :** *[à compléter]*
- **Date :** Juin 2026


## Sommaire

1. Introduction et contexte
2. Présentation du projet
3. Architecture générale
4. Choix technologiques et justifications
5. Modèle de données
6. Fonctionnalités détaillées
7. Référence de l'API
8. Sécurité
9. Tests et qualité
10. Conteneurisation et déploiement
11. Méthodologie et gestion de versions
12. Difficultés rencontrées et solutions
13. Compétences mobilisées
14. Évolutions futures
15. Conclusion
16. Annexes


## 1. Introduction et contexte

### 1.1 Contexte sociétal

L'isolement social est un phénomène croissant dans les villes. Il touche
particulièrement les **étudiants** éloignés de leur famille, les **personnes
âgées** vivant seules, les **nouveaux arrivants** dans un quartier qui n'ont pas
encore de réseau, et les **foyers à budget contraint**. Le repas, moment social
par excellence, devient pour ces personnes un acte solitaire.

À cet isolement s'ajoute une dimension économique et écologique : **cuisiner pour
une seule personne est peu rentable**. Les portions vendues en supermarché sont
calibrées pour plusieurs convives, ce qui génère du **gaspillage alimentaire** et
un coût par repas plus élevé. Manger ensemble permettrait à la fois de rompre
l'isolement, de partager les coûts et de réduire le gaspillage.

### 1.2 Problématique

Comment **mettre en relation simplement** des habitants d'un même quartier autour
de repas partagés, tout en gérant les contraintes pratiques (allergies, places,
coûts), la **coordination** entre participants et la **confiance** entre des
personnes qui ne se connaissent pas ?

### 1.3 Objectifs du projet

L'objectif est de concevoir et développer une **application complète et
fonctionnelle**, depuis la base de données jusqu'à l'interface mobile, en
respectant une démarche professionnelle :

- proposer une expérience simple : proposer ou rejoindre un repas en quelques
  clics ;
- gérer toute la logistique (places, allergies, répartition des coûts) ;
- favoriser la coordination (chat) et la confiance (notations) ;
- respecter les bonnes pratiques de **sécurité**, de **test** et de
  **déploiement**.

### 1.4 Public cible

| Persona | Besoin principal |
|---|---|
| Étudiant | Manger équilibré à petit prix, rencontrer du monde |
| Personne âgée | Rompre la solitude, partager un moment convivial |
| Nouvel arrivant | S'intégrer dans le quartier |
| Cuisinier passionné | Partager sa cuisine, rentabiliser ses portions |


## 2. Présentation du projet

### 2.1 Concept

**CuisineEnsemble** est une plateforme web et mobile (PWA) qui met en relation des
habitants autour de repas partagés. Un utilisateur **cuisinier** propose un repas
(titre, description, date, lieu, prix par personne, nombre de places, allergènes,
régimes). D'autres utilisateurs **convives** s'y inscrivent. La plateforme prend
en charge la logistique (places, coûts, allergies), la coordination (chat), la
confiance (notations) et la découverte (carte du quartier).

### 2.2 Cas d'usage (user stories)

| En tant que… | je veux… | afin de… |
|---|---|---|
| Visiteur | créer un compte et me connecter | accéder à la plateforme |
| Cuisinier | proposer un repas | partager un moment et mes plats |
| Cuisinier | modifier ou annuler mon repas | gérer mes propositions |
| Convive | parcourir les repas disponibles | trouver un repas qui me convient |
| Convive | filtrer « mes repas » / « disponibles » | m'y retrouver rapidement |
| Convive | m'inscrire / me désinscrire | participer ou me retirer |
| Participant | discuter dans un chat | coordonner le repas |
| Participant | noter après le repas | construire la confiance |
| Utilisateur | voir les repas sur une carte | repérer ce qui est proche |

### 2.3 Fonctionnalités

1. **Comptes & profils** : inscription, connexion, contraintes alimentaires.
2. **Proposition de repas** : création, consultation, modification, suppression.
3. **Inscriptions** : s'inscrire / se désinscrire, avec gestion des places.
4. **Répartition des coûts** : contribution par convive calculée automatiquement.
5. **Chat temps réel** : un fil de discussion par repas (WebSocket).
6. **Notation** : notes mutuelles après le repas, réputation sur le profil.
7. **Carte** : repas localisés (Leaflet + OpenStreetMap).
8. **PWA** : application installable sur mobile.

### 2.4 Périmètre (méthode MoSCoW)

| Priorité | Éléments |
|---|---|
| **Must** | Comptes, CRUD repas, inscriptions, répartition, sécurité |
| **Should** | Chat temps réel, carte, notations |
| **Could** | PWA, filtres, réputation détaillée |
| **Won't (cette version)** | **Paiement réel**, messagerie privée, modération avancée |

> **Le paiement réel est volontairement hors périmètre.** La plateforme calcule et
> **affiche** le montant dû par convive, mais ne réalise **aucune transaction
> bancaire**. Une intégration de paiement (type Stripe) imposerait des contraintes
> réglementaires et de conformité hors du cadre pédagogique. Le règlement se fait
> « hors plateforme ».

![Page de connexion de l'application](img/login.png)


## 3. Architecture générale

### 3.1 Vue d'ensemble

L'application suit une architecture **client-serveur découplée**, organisée en
trois services indépendants :

```
┌─────────────────┐     HTTPS / REST      ┌──────────────────┐
│  Frontend React │ ───────────────────►  │  Backend FastAPI │
│  (navigateur)   │ ◄──── WebSocket ────► │   (API + chat)   │
└─────────────────┘     (chat live)       └────────┬─────────┘
                                                   │ SQLAlchemy (ORM)
                                                   ▼
                                          ┌──────────────────┐
                                          │   PostgreSQL     │
                                          └──────────────────┘

        Le tout orchestré localement par docker-compose.
```

Ce découplage présente plusieurs avantages : le frontend et le backend peuvent
évoluer indépendamment, être déployés séparément, et le backend peut servir
d'autres clients (par exemple une future application native).

### 3.2 Le frontend

Le frontend est une **Single Page Application (SPA)** développée en **React**. Il
s'exécute entièrement dans le navigateur, gère la navigation par URL
(react-router) et consomme l'API du backend via des requêtes HTTP (axios). L'état
de connexion (jeton JWT, profil) est partagé dans toute l'application grâce à un
**contexte React**. L'application est une **PWA** : elle est installable et
dispose d'un service worker.

### 3.3 Le backend

Le backend est une API **FastAPI** (Python). Il expose :

- une **API REST** pour les opérations classiques (comptes, repas, inscriptions,
  notes) ;
- un canal **WebSocket** pour le chat en temps réel.

Il s'appuie sur **Pydantic** pour valider les données entrantes et sortantes, sur
**SQLAlchemy** (ORM) pour dialoguer avec la base, et sur **JWT** pour
l'authentification. La documentation interactive (Swagger) est générée
automatiquement.

### 3.4 La base de données

**PostgreSQL** stocke l'ensemble des données métier. Le domaine étant fortement
relationnel, les relations sont exprimées par des **clés étrangères**, garantissant
l'**intégrité référentielle** (impossible d'inscrire quelqu'un à un repas
inexistant, par exemple). L'évolution du schéma est gérée par des **migrations
Alembic** versionnées.

### 3.5 Flux d'une requête authentifiée

1. L'utilisateur se connecte ; le backend vérifie ses identifiants et renvoie un
   **jeton JWT signé**.
2. Le frontend stocke ce jeton et l'ajoute automatiquement (intercepteur axios) à
   l'en-tête `Authorization` de chaque requête.
3. Le backend valide le jeton (signature + expiration) via une **dépendance**
   FastAPI, identifie l'utilisateur, puis exécute la logique métier.
4. La réponse, validée par un schéma Pydantic, est renvoyée au frontend.

### 3.6 Arborescence du projet

```
cuisine/
├── docker-compose.yml        # Orchestration : base + backend + frontend
├── .env.example              # Modèle de configuration
├── README.md                 # Guide d'installation et de démarrage
├── backend/                  # API FastAPI
│   ├── app/
│   │   ├── models/           # Modèles SQLAlchemy (tables)
│   │   ├── schemas/          # Schémas Pydantic (validation)
│   │   ├── routers/          # Routes par domaine (auth, meals, chat…)
│   │   ├── security.py       # Hachage + JWT
│   │   ├── dependencies.py   # get_current_user
│   │   └── main.py           # Application FastAPI
│   ├── alembic/              # Migrations
│   ├── tests/                # Suite pytest
│   └── seed.py               # Données de démonstration
├── frontend/                 # Application React (Vite)
│   └── src/                  # Composants, pages, contexte, styles
├── deploy/                   # Exemple HTTPS (NGINX)
└── docs/                     # Documentation et rapport
```


## 4. Choix technologiques et justifications

Chaque choix est accompagné de sa justification et, le cas échéant, de
l'alternative écartée — exactement ce qu'un jury attend.

### 4.1 React (frontend)

**Rôle :** construire l'interface (liste des repas, formulaires, chat, carte).
**Pourquoi :** l'application possède beaucoup d'**état dynamique** (listes qui se
mettent à jour, chat temps réel, filtres). Le modèle à base de composants et de
*hooks* de React (`useState`, `useEffect`, contexte) est conçu pour cela.
**Alternative écartée :** du JavaScript « vanilla » manipulant le DOM à la main
suffirait pour un site statique mais deviendrait vite ingérable.

### 4.2 Vite (outil de build)

**Rôle :** serveur de développement et *bundler*. **Pourquoi :** démarrage quasi
instantané, rechargement à chaud rapide, configuration simple. Plus moderne et
léger que les anciens outils (Create React App / Webpack).

### 4.3 Bootstrap + thème personnalisé

**Rôle :** mise en forme responsive. **Pourquoi :** obtenir rapidement une
interface propre et adaptative. Un **thème CSS maison** (palette chaleureuse,
typographie, ombres) a été ajouté par-dessus pour donner une identité moderne sans
réinventer toute la grille CSS.

### 4.4 PWA (Progressive Web App)

**Rôle :** rendre l'application installable sur mobile. **Pourquoi :** le cas
d'usage est local et mobile ; la PWA répond à ce besoin sans développer une
application native (hors périmètre).

### 4.5 Python + FastAPI (backend)

**Rôle :** exposer l'API REST et gérer le chat WebSocket. **Pourquoi :**

- FastAPI est **asynchrone nativement**, idéal pour gérer simultanément des
  requêtes REST et des connexions WebSocket persistantes ;
- il génère **automatiquement** la documentation Swagger ;
- il s'appuie sur le **typage** (Pydantic) pour valider les données.

**Alternative écartée :** **Flask** (synchrone par défaut, moins adapté au temps
réel) ; **Node/Express** (un seul langage front+back, mais on privilégie Python
pour le typage Pydantic et la cohérence).

### 4.6 Pydantic (validation)

**Rôle :** définir la forme des données d'API et les valider automatiquement.
**Pourquoi :** une donnée invalide (email mal formé, note hors plage) est rejetée
**avant** d'atteindre la logique métier, ce qui réduit les bugs et sécurise l'API.

### 4.7 JWT (authentification)

**Rôle :** sécuriser l'API. **Pourquoi :** standard pour une API REST **sans état**
(stateless) ; le serveur n'a pas à stocker de session, ce qui simplifie le
déploiement et le passage à l'échelle. Bien adapté à une SPA.

### 4.8 PostgreSQL (base de données)

**Rôle :** stocker toutes les données métier. **Pourquoi :** le domaine est
**fortement relationnel** ; les clés étrangères garantissent l'intégrité.
PostgreSQL est robuste, gratuit et standard.
**Alternative écartée :** **MongoDB / NoSQL** conviendrait mal à des données aussi
liées (perte de l'intégrité référentielle).

### 4.9 SQLAlchemy (ORM)

**Rôle :** faire le pont entre objets Python et tables SQL. **Pourquoi :** réduit
les erreurs, **évite les injections SQL**, rend le code plus lisible et portable.

### 4.10 Alembic (migrations)

**Rôle :** versionner l'évolution du schéma. **Pourquoi :** indispensable dès qu'on
fait évoluer le modèle ; chaque changement est tracé et réversible.

### 4.11 Leaflet + OpenStreetMap (carte)

**Rôle :** afficher la carte des repas. **Pourquoi :** **gratuit et sans clé
d'API**, contrairement à Google Maps (payant au-delà d'un quota, carte bancaire
requise). Le géocodage des adresses utilise **Nominatim**, également gratuit.

### 4.12 Docker + docker-compose (déploiement)

**Rôle :** empaqueter et lancer les trois services ensemble. **Pourquoi :**
garantit un démarrage **à l'identique** sur n'importe quelle machine (« ça marche
chez moi » résolu).

### 4.13 Récapitulatif

| Couche | Technologie |
|---|---|
| Interface | React, Vite, Bootstrap (+ thème), PWA |
| API / Backend | Python, FastAPI, Pydantic, WebSocket, JWT |
| Base de données | PostgreSQL, SQLAlchemy, Alembic |
| Carte | Leaflet, OpenStreetMap, Nominatim |
| Sécurité | bcrypt, JWT, en-têtes HTTP, CORS, HTTPS |
| Déploiement | Docker, docker-compose |
| Tests | pytest |


## 5. Modèle de données

### 5.1 Diagramme entité-association (simplifié)

```
 User 1───* Meal           (un cuisinier propose plusieurs repas)
 User 1───* Registration *───1 Meal   (inscriptions : convive ↔ repas)
 User 1───* Message *───1 Meal        (messages de chat)
 User 1───* Rating  *───1 Meal        (notes, dans le contexte d'un repas)
 User 1───* Rating               (un utilisateur donne et reçoit des notes)
```

### 5.2 Détail des tables

**User**

| Colonne | Type | Détail |
|---|---|---|
| id | entier | clé primaire |
| nom | texte | |
| email | texte | **unique** |
| hashed_password | texte | empreinte bcrypt |
| contraintes_alimentaires | tableau de texte | ex. {"végétarien"} |
| latitude / longitude | réel | position |

**Meal**

| Colonne | Type | Détail |
|---|---|---|
| id | entier | clé primaire |
| titre, description | texte | |
| date_heure | horodatage (avec fuseau) | |
| latitude, longitude | réel | lieu |
| prix_par_personne | numérique(10,2) | montant exact |
| nombre_max_convives | entier | |
| allergenes, regimes_compatibles | tableaux de texte | |
| cuisinier_id | entier | **clé étrangère → User** |

**Registration** (table d'association)

| Colonne | Type | Détail |
|---|---|---|
| id | entier | clé primaire |
| convive_id | entier | clé étrangère → User |
| repas_id | entier | clé étrangère → Meal |
| statut | texte | en_attente / confirmee / annulee |

*Contrainte d'unicité : (convive_id, repas_id) — pas de double inscription.*

**Message**

| Colonne | Type | Détail |
|---|---|---|
| id | entier | clé primaire |
| contenu | texte | |
| horodatage | horodatage | rempli par la base |
| auteur_id | entier | clé étrangère → User |
| repas_id | entier | clé étrangère → Meal |

**Rating**

| Colonne | Type | Détail |
|---|---|---|
| id | entier | clé primaire |
| valeur | entier | **contrainte 1 ≤ valeur ≤ 5** |
| commentaire | texte | optionnel |
| noteur_id | entier | clé étrangère → User |
| note_id | entier | clé étrangère → User |
| repas_id | entier | clé étrangère → Meal |

*Contrainte d'unicité : (noteur_id, note_id, repas_id) — un seul avis par couple.*

### 5.3 Choix de typage notables

- **`numeric(10,2)`** pour le prix : type décimal exact, adapté à l'argent (les
  flottants introduiraient des erreurs d'arrondi).
- **Tableaux PostgreSQL** (`ARRAY`) pour les listes (contraintes, allergènes,
  régimes) : plusieurs valeurs par champ sans table supplémentaire.
- **Horodatage avec fuseau** pour les dates de repas et de messages.

### 5.4 Intégrité garantie par la base

- email **unique** (pas de doublon de compte) ;
- **unicité d'inscription** (un convive ne s'inscrit qu'une fois par repas) ;
- **note entre 1 et 5** (contrainte CHECK) ;
- **unicité d'une note** par couple noteur/noté/repas ;
- **clés étrangères** : impossible de référencer un utilisateur ou un repas
  inexistant.

### 5.5 Migrations

Deux migrations Alembic ont été générées et appliquées : la **création initiale**
des cinq tables, puis l'ajout de la **contrainte d'unicité** des notes. L'URL de la
base n'est jamais écrite en dur : elle est injectée depuis les variables
d'environnement.


## 6. Fonctionnalités détaillées

### 6.1 Authentification (JWT + bcrypt)

À l'inscription, le mot de passe est **haché avec bcrypt** avant stockage. bcrypt
intègre un **sel aléatoire** (deux mots de passe identiques donnent des empreintes
différentes) et est volontairement lent, ce qui résiste aux attaques par force
brute.

```python
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())
```

À la connexion, le serveur émet un **jeton JWT** contenant l'identifiant de
l'utilisateur (`sub`) et une date d'expiration (`exp`) :

```python
def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret_key,
                      algorithm=settings.jwt_algorithm)
```

Les routes protégées utilisent une **dépendance** qui valide le jeton et fournit
l'utilisateur courant ; sans jeton valide, l'accès est refusé (401).

### 6.2 Gestion des repas

Le CRUD complet est implémenté. L'auteur d'un repas en devient le **cuisinier** ;
seules les routes de **modification** et **suppression** sont réservées au
propriétaire (sinon **403 Forbidden**). La liste des repas est enrichie, pour
l'utilisateur connecté, de son **statut** (cuisinier, inscrit) et du nombre
d'inscrits — ce qui alimente l'affichage des badges et les filtres côté interface.

![Liste des repas : statut (inscrit / cuisinier), filtres, répartition](img/meals.png)

### 6.3 Inscriptions et cas limites

L'inscription et la désinscription gèrent rigoureusement les cas limites :

| Situation | Réponse |
|---|---|
| Inscription à un repas complet | 409 Conflict |
| Double inscription au même repas | 409 Conflict |
| Cuisinier s'inscrivant à son propre repas | 400 Bad Request |
| Désinscription sans être inscrit | 404 Not Found |
| Modifier/supprimer le repas d'un autre | 403 Forbidden |
| Repas inexistant | 404 Not Found |
| Réduire le maximum sous le nombre d'inscrits | 400 Bad Request |
| Accès sans jeton | 401 Unauthorized |

### 6.4 Répartition des coûts

Le détail d'un repas calcule la répartition **à la volée** (toujours à jour) :

- `contribution_par_convive` = prix par personne fixé par le cuisinier ;
- `cout_total` = prix par personne × nombre d'inscrits **actuels** ;
- `places_restantes` = nombre max − inscrits.

*Exemple :* pour un repas à 12,50 € avec 2 inscrits, chaque convive contribue à
12,50 € et le coût total collecté est de 25,00 €. **Aucun paiement** n'est traité :
seuls les montants sont affichés.

### 6.5 Carte et géocodage

Chaque repas est positionné par un marqueur sur une carte **Leaflet +
OpenStreetMap**. Au clic, une infobulle affiche titre, date et prix avec un lien
vers le détail. La carte se centre sur la position de l'utilisateur (API de
géolocalisation du navigateur), sinon sur une position par défaut.

À la création d'un repas, l'utilisateur **n'a pas à saisir de coordonnées** : il
tape une **adresse** (convertie en latitude/longitude par géocodage **Nominatim**)
ou **clique sur la carte** (géocodage inverse pour retrouver l'adresse). En base,
on stocke toujours latitude/longitude.

![Carte des repas (Leaflet + OpenStreetMap)](img/map.png)

### 6.6 Chat en temps réel (WebSocket)

Chaque repas dispose d'une **salle** de discussion. Un **gestionnaire de
connexions** regroupe les sockets actifs par repas et **diffuse** chaque nouveau
message à tous les participants connectés :

```python
class ConnectionManager:
    def __init__(self):
        self.rooms: dict[int, list[WebSocket]] = {}

    async def broadcast(self, meal_id: int, message: dict):
        for ws in list(self.rooms.get(meal_id, [])):
            await ws.send_json(message)
```

Chaque message reçu est d'abord **persisté** en base, puis diffusé. L'**historique**
est rechargé à l'ouverture via une route REST. L'accès est **réservé aux
participants** : l'authentification se fait par le jeton JWT transmis en paramètre
d'URL (l'API WebSocket du navigateur n'autorise pas d'en-tête `Authorization`), et
le contrôle « participant » est effectué **avant** d'accepter la connexion.

### 6.7 Notation et réputation

Après un **repas passé**, le cuisinier note ses convives et les convives notent le
cuisinier (valeur de 1 à 5 + commentaire). Les règles sont strictes :

| Règle | Comportement |
|---|---|
| Repas pas encore passé | refus (400) |
| Noteur non-participant | refus (403) |
| Auto-notation | refus (400) |
| Note convive → convive | refus (400) — seul le sens cuisinier ↔ convive est permis |
| Doublon (même noteur/noté/repas) | refus (409) + contrainte d'unicité en base |
| Note hors plage 1–5 | refus (422) |

La **réputation** (note moyenne + nombre d'avis) est calculée par agrégation SQL
sur les notes reçues, et affichée sur le profil de chaque utilisateur.


## 7. Référence de l'API

| Méthode | Route | Protégée | Rôle |
|---|---|:---:|---|
| GET | `/health` | non | Test de disponibilité |
| POST | `/auth/register` | non | Créer un compte |
| POST | `/auth/login` | non | Se connecter (renvoie un JWT) |
| GET | `/auth/me` | oui | Profil de l'utilisateur courant |
| POST | `/meals` | oui | Créer un repas |
| GET | `/meals` | oui | Lister les repas (+ statut utilisateur) |
| GET | `/meals/{id}` | oui | Détail + répartition + convives |
| PUT | `/meals/{id}` | oui* | Modifier son repas |
| DELETE | `/meals/{id}` | oui* | Supprimer son repas |
| POST | `/meals/{id}/register` | oui | S'inscrire |
| DELETE | `/meals/{id}/register` | oui | Se désinscrire |
| GET | `/meals/{id}/registrations` | oui | Lister les convives |
| GET | `/meals/{id}/messages` | oui | Historique du chat |
| WS | `/ws/meals/{id}/chat` | oui | Chat temps réel |
| POST | `/meals/{id}/ratings` | oui | Noter (après repas passé) |
| GET | `/meals/{id}/ratings` | oui | Notes d'un repas |
| GET | `/users/{id}/reputation` | oui | Réputation d'un utilisateur |
| GET | `/users/{id}` | oui | Profil public + avis reçus |

\* réservé au cuisinier propriétaire du repas.

> La documentation interactive (Swagger), générée automatiquement par FastAPI, est
> disponible sur `/docs` et permet de tester chaque route.


## 8. Sécurité

La plateforme manipule des **données personnelles** (identité, localisation,
contraintes alimentaires). La sécurité a fait l'objet d'un audit dédié.

### 8.1 Mots de passe

Hachés avec **bcrypt** (sel aléatoire, fonction lente). Le hash n'apparaît dans
**aucune** réponse de l'API : les schémas de sortie n'exposent que des données
publiques. Vérification : en base, le hash commence par `$2b$`.

### 8.2 Gestion des jetons

Les jetons **JWT** sont **signés** avec une clé secrète et comportent une **date
d'expiration**. Un jeton **expiré** ou **mal signé** est rejeté (401), ce qui a été
vérifié par des tests dédiés. La clé secrète provient d'une **variable
d'environnement** (jamais en dur dans le code).

### 8.3 Validation des entrées

**Pydantic** valide toutes les données entrantes (types, format d'email, longueur
du mot de passe, note entre 1 et 5). Une donnée invalide est rejetée en **422**
avant d'atteindre la logique métier.

### 8.4 Correspondance avec l'OWASP Top 10

| Risque OWASP | Mesure mise en place |
|---|---|
| A01 — Contrôle d'accès défaillant | Routes protégées par JWT ; vérification du propriétaire (403) |
| A02 — Défaillances cryptographiques | bcrypt, secrets en variables d'env, HTTPS en production |
| A03 — Injection | ORM SQLAlchemy (requêtes paramétrées) |
| A05 — Mauvaise configuration | En-têtes de sécurité, CORS restreint |
| A07 — Authentification défaillante | JWT signé + expiration ; messages d'erreur uniformes |

### 8.5 En-têtes de sécurité

Un middleware ajoute à chaque réponse : `X-Content-Type-Options: nosniff`
(anti-MIME-sniffing), `X-Frame-Options: DENY` (anti-clickjacking),
`Referrer-Policy: no-referrer`, et une `Permissions-Policy` restrictive.

### 8.6 CORS

Les appels à l'API depuis le navigateur sont restreints à l'**origine du
frontend** (variable `CORS_ORIGINS`), avec des méthodes et en-têtes explicites.
L'authentification se faisant par jeton Bearer (pas de cookie), les *credentials*
CORS sont désactivés.

### 8.7 HTTPS en production

En production, un **reverse proxy** (NGINX) termine le TLS, ajoute l'en-tête
**HSTS** et relaie vers le frontend et l'API. Un exemple commenté est fourni dans
`deploy/nginx.https.example.conf`. Les certificats peuvent être obtenus
gratuitement (Let's Encrypt).


## 9. Tests et qualité

### 9.1 Stratégie

Le backend est couvert par une suite de **42 tests automatisés** (pytest),
couvrant les **cas nominaux** et les **cas limites** de chaque domaine. Ce sont des
**tests d'intégration** : ils passent par les vraies routes HTTP (et WebSocket) via
le client de test de FastAPI, vérifiant ainsi le comportement réel de l'API.

### 9.2 Infrastructure

- Les tests s'exécutent contre une **base PostgreSQL dédiée** (`..._test`), créée
  automatiquement, distincte de la base de développement.
- Le **schéma est recréé à neuf avant chaque test** et supprimé après, garantissant
  une **isolation** totale (aucun test ne dépend d'un autre).
- Des *fixtures* fabriquent rapidement des utilisateurs et des repas.

### 9.3 Répartition des tests

| Fichier | Domaine | Nombre |
|---|---|---|
| `test_auth.py` | Authentification | 11 |
| `test_meals.py` | Repas, inscriptions, répartition | 14 |
| `test_ratings.py` | Notations & réputation | 11 |
| `test_chat.py` | Chat (REST + WebSocket) | 5 |
| **Total** | | **42** |

Exemples de cas vérifiés : hachage en base, doublon d'email, jeton
absent/invalide/expiré, répartition correcte, repas complet, double inscription,
droits du cuisinier, sens cuisinier↔convive des notes, anti-doublon, repas futur,
moyenne de réputation, échange WebSocket et persistance, rejet d'un non-participant.

### 9.4 Résultat

À l'exécution (`docker compose exec backend pytest`), **les 42 tests passent**
(`42 passed`).


## 10. Conteneurisation et déploiement

### 10.1 Conteneurisation

Chaque service (base, backend, frontend) tourne dans son **conteneur Docker**. Les
images sont construites à partir de `Dockerfile` optimisés (installation des
dépendances avant la copie du code pour profiter du cache).

### 10.2 Orchestration

`docker-compose.yml` décrit les trois services. Points notables :

- un **volume** assure la **persistance** des données PostgreSQL ;
- un **healthcheck** garantit que le backend ne démarre qu'une fois la base prête
  (`depends_on: condition: service_healthy`) ;
- le **code est monté** en développement pour le rechargement à chaud ;
- un **volume anonyme** protège les `node_modules` du frontend.

### 10.3 Variables d'environnement

| Variable | Rôle |
|---|---|
| `POSTGRES_USER/PASSWORD/DB/HOST/PORT` | Connexion à la base |
| `JWT_SECRET_KEY` | Secret de signature des jetons |
| `JWT_ALGORITHM` | Algorithme (HS256) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Durée de validité d'un jeton |
| `CORS_ORIGINS` | Origines autorisées (frontend) |
| `VITE_API_URL` | URL de l'API pour le frontend |

Les secrets sont dans un fichier `.env` **non versionné** ; seul `.env.example`
(documentation) est suivi par Git.

### 10.4 Démarrage

```bash
cp .env.example .env
docker compose up --build
docker compose exec backend alembic upgrade head
docker compose exec backend python seed.py   # données de démo (optionnel)
```


## 11. Méthodologie et gestion de versions

### 11.1 Démarche itérative

Le projet a été construit **étape par étape**, chaque étape étant **réellement
testée** (vérification fonctionnelle) avant de passer à la suivante.

| # | Étape | Validation |
|---|---|---|
| 1 | Squelette (FastAPI + PostgreSQL + Docker) | `/health` répond, base joignable |
| 2 | Modèle de données + migration | tables créées, relations testées |
| 3 | Authentification JWT | inscription → connexion → route protégée |
| 4 | Cœur métier (repas, inscriptions, répartition) | cas limites vérifiés |
| 5 | Frontend React | parcours navigateur |
| 6 | Carte Leaflet | marqueurs, géocodage |
| 7 | Chat WebSocket | échange temps réel à deux clients |
| 8 | Notations | règles et réputation |
| 9 | Sécurité & PWA | audit, installabilité |

### 11.2 Gestion de versions (Git)

Le code est suivi avec **Git**, avec un historique **clair et progressif** : un
commit par étape, puis par fonctionnalité (statut sur les cartes, filtres, refonte
visuelle, tests, documentation). Chaque message de commit décrit précisément le
contenu de la modification.

### 11.3 Documentation

Le projet est accompagné d'une **documentation technique détaillée**
(`docs/DOCUMENTATION_TECHNIQUE.md`), d'un **README** d'installation complet (incluant
l'installation de A à Z sous Windows 11 et une section dépannage) et du présent
rapport.


## 12. Difficultés rencontrées et solutions

Comme dans tout projet réel, plusieurs difficultés techniques ont été rencontrées
et résolues :

| Difficulté | Cause | Solution |
|---|---|---|
| Alembic ne trouvait pas le package `app` | dossier de travail absent du chemin Python | directive `prepend_sys_path = .` |
| Le navigateur bloquait les appels API | politique CORS | middleware CORS limité à l'origine du frontend |
| Dépendances npm écrasées par Docker | montage du code sur `node_modules` | volume anonyme dédié |
| Backend qui plante au démarrage | variables JWT non transmises au conteneur | ajout dans le bloc `environment` |
| Réécriture de l'historique Git | filtre `sed` incompatible busybox | filtre `awk` portable + restauration |

Chacune a été identifiée grâce à une **vérification systématique** de chaque étape,
ce qui est précisément l'intérêt de tester réellement plutôt que de supposer.


## 13. Compétences mobilisées

Le projet mobilise un large éventail de compétences, cohérent avec un référentiel
B1 → B3 :

| Domaine | Compétences |
|---|---|
| Front-end | React, HTML/CSS, responsive, PWA |
| Back-end | Python, API REST, WebSocket, asynchrone |
| Données | Modélisation relationnelle, SQL, ORM, migrations |
| Sécurité | Authentification, hachage, JWT, OWASP, HTTPS |
| Tests | Tests automatisés, cas limites, isolation |
| DevOps | Docker, conteneurisation, déploiement |
| Méthode | Git, démarche itérative, documentation |

Un point pédagogique important : savoir **distinguer** « ce dont l'application a
besoin » de « ce que je sais faire ». Certaines technologies (Kubernetes par
exemple) seraient surdimensionnées pour une application de quartier ; elles sont
documentées comme **démonstrations de compétence**, pas comme besoins réels.


## 14. Évolutions futures (niveau B3)

Conçues pour s'ajouter **sans réécrire** l'existant :

- **NoSQL (MongoDB)** : archivage des messages de chat ou stockage de logs
  applicatifs, pour démontrer la compétence NoSQL sur une donnée non-relationnelle.
- **CI/CD (GitHub Actions)** : pipeline automatisé qui lance les tests et construit
  les images Docker à chaque push.
- **Cloud (AWS / Azure / GCP)** : déploiement des conteneurs sur un service managé.
- **Orchestration (Kubernetes)** : à présenter comme démonstration de compétence
  (techniquement surdimensionné pour une app de quartier).
- **Supervision (Prometheus / Grafana / ELK)** : métriques et centralisation des
  logs.
- **Automatisation & sauvegarde (Bash / Ansible)** : scripts de déploiement et
  stratégie de backup de la base.
- **Tests front-end (Vitest / Testing Library)** pour compléter la couverture.


## 15. Conclusion

CuisineEnsemble est une application **complète et fonctionnelle**, couvrant
l'intégralité du périmètre fixé : de la base de données sécurisée à l'interface
mobile, en passant par le temps réel et la cartographie. Le projet démontre la
maîtrise d'une **chaîne de développement moderne** — architecture découplée,
conteneurisation, sécurité conforme aux bonnes pratiques, tests automatisés et
gestion de versions rigoureuse.

Au-delà de la technique, le projet répond à un **besoin social réel** : rompre
l'isolement et favoriser le lien de quartier autour d'un repas. La démarche
itérative et la vérification systématique de chaque étape ont permis d'obtenir un
résultat **fiable et documenté**, constituant une base solide pour les extensions
de niveau B3.


## 16. Annexes

### Annexe A — Comptes de démonstration

Mot de passe commun : `password123`.
`alice@demo.fr`, `bob@demo.fr`, `carla@demo.fr`, `david@demo.fr`,
`emma@demo.fr`, `farid@demo.fr`.

### Annexe B — Commandes utiles

```bash
# Démarrage
docker compose up --build
docker compose exec backend alembic upgrade head
docker compose exec backend python seed.py

# Tests
docker compose exec backend pip install -r requirements-dev.txt
docker compose exec backend pytest

# Accès à la base
docker compose exec db psql -U cuisine -d cuisine_ensemble
```

### Annexe C — Glossaire

- **API REST** : interface web standard fondée sur les méthodes HTTP.
- **JWT** : jeton signé prouvant l'identité d'un utilisateur, sans session serveur.
- **ORM** : couche qui mappe objets (code) et tables (base).
- **PWA** : application web installable, utilisable comme une app mobile.
- **WebSocket** : connexion persistante permettant au serveur de pousser des
  données au client en temps réel.
- **CORS** : mécanisme contrôlant quels sites peuvent appeler une API.
- **Géocodage** : conversion d'une adresse en coordonnées (et inversement).

### Annexe D — Webographie

- React — <https://react.dev>
- FastAPI — <https://fastapi.tiangolo.com>
- PostgreSQL — <https://www.postgresql.org>
- SQLAlchemy — <https://www.sqlalchemy.org>
- Leaflet — <https://leafletjs.com> · OpenStreetMap — <https://www.openstreetmap.org>
- Docker — <https://docs.docker.com>
- OWASP Top 10 — <https://owasp.org/www-project-top-ten/>
