# CuisineEnsemble — Document de cadrage technique

*Projet B1 → B3 — Plateforme de repas partagés de quartier*
*Document destiné à préparer le développement (notamment avec Claude Code).*

---

## 1. Présentation du sujet

### 1.1 Le problème

L'isolement alimentaire et social touche de nombreuses personnes : étudiants, personnes âgées, nouveaux arrivants dans un quartier, foyers à budget contraint. Manger seul est à la fois un facteur d'isolement et, souvent, une source de gaspillage (cuisiner pour une personne est peu rentable et peu motivant).

### 1.2 La solution

**CuisineEnsemble** est une plateforme web (et mobile via PWA) qui met en relation des habitants d'un même quartier autour de repas partagés. Un utilisateur « cuisinier » propose un repas ; d'autres utilisateurs « convives » s'y inscrivent. La plateforme gère l'organisation logistique (places, coûts, allergies), la coordination (chat), la confiance (notations) et la découverte (carte du quartier).

### 1.3 Les fonctionnalités attendues

1. **Proposition de repas** : un cuisinier crée un repas avec un titre, une description, une date/heure, un lieu, un nombre de convives maximum et un prix par personne.
2. **Gestion des allergies et régimes** : chaque repas indique les allergènes présents et les régimes compatibles (végétarien, halal, sans gluten, etc.) ; chaque utilisateur renseigne ses contraintes.
3. **Répartition automatique des coûts** : la plateforme calcule la contribution de chaque convive en fonction du prix par personne et du nombre d'inscrits.
4. **Chat de groupe** : un fil de discussion par repas pour coordonner (qui apporte quoi, heure d'arrivée, etc.).
5. **Système de notation** : après le repas, cuisinier et convives se notent mutuellement, ce qui construit une réputation.
6. **Carte des repas** : une carte affiche les repas disponibles à proximité.

### 1.4 Le périmètre (ce qu'on fait / ce qu'on ne fait pas)

Pour un projet maîtrisable, on pose un périmètre clair.

**Inclus** : comptes utilisateurs, profils avec contraintes alimentaires, CRUD des repas, inscriptions, calcul de répartition, chat par repas, notations, carte.

**Exclus (ou simulé)** : le paiement réel. On gère le **calcul** de la répartition des coûts, mais pas la transaction bancaire elle-même (qui imposerait une intégration type Stripe, des contraintes réglementaires et de la conformité hors périmètre pédagogique). Le montant dû est affiché ; le règlement se fait « hors plateforme » dans cette version.

---

## 2. Vue d'ensemble de l'architecture

L'application suit une architecture **client-serveur découplée** :

- un **frontend** (React) qui s'exécute dans le navigateur et consomme une API ;
- un **backend** (FastAPI) qui expose une **API REST** + un canal **WebSocket** pour le chat ;
- une **base de données** relationnelle (PostgreSQL) ;
- le tout **conteneurisé avec Docker** pour un démarrage reproductible.

```
┌─────────────────┐      HTTPS / REST       ┌──────────────────┐
│                 │ ──────────────────────► │                  │
│  Frontend React │                         │  Backend FastAPI │
│   (navigateur)  │ ◄────── WebSocket ─────► │   (API + chat)   │
│                 │        (chat live)      │                  │
└─────────────────┘                         └────────┬─────────┘
                                                      │ SQLAlchemy (ORM)
                                                      ▼
                                             ┌──────────────────┐
                                             │   PostgreSQL     │
                                             └──────────────────┘

         Tout est orchestré localement via docker-compose.
```

---

## 3. Choix techniques détaillés

Chaque choix ci-dessous est accompagné de sa **justification** et, quand c'est utile, de l'**alternative écartée** — précisément ce qu'un jury attend en soutenance.

### 3.1 Frontend

#### React.js *(modules 2WEB1, 2WEB2)*
**Rôle** : construire l'interface (liste des repas, formulaires, chat, carte, profil).
**Pourquoi** : l'application a beaucoup d'état dynamique (une liste de repas qui se met à jour, un chat qui reçoit des messages en direct, des filtres). React et son système de composants + hooks (`useState`, `useEffect`) sont conçus exactement pour ça, et c'est la compétence ciblée par le référentiel.
**Alternative écartée** : du JavaScript « vanilla » manipulant le DOM à la main (1WEB3) suffirait pour un site statique, mais deviendrait vite ingérable avec un chat temps réel et des mises à jour fréquentes.

#### HTML5 / CSS3 *(module 1WEB3)*
**Rôle** : structure sémantique et mise en forme. C'est le socle, utilisé à travers React (JSX produit du HTML).
**Pourquoi** : indispensable et transverse ; mobilisé naturellement par React.

#### Bootstrap
**Rôle** : framework CSS pour un design responsive rapide (grille, composants prêts à l'emploi).
**Pourquoi** : permet d'obtenir une interface propre et adaptative sans réinventer le CSS, et de se concentrer sur la logique métier. On gagne du temps là où il n'y a pas de valeur pédagogique à coder le CSS de zéro.

#### Progressive Web App (PWA) *(module 2WEB2)*
**Rôle** : rendre l'app installable sur mobile et utilisable dans de bonnes conditions sur téléphone.
**Pourquoi** : le cas d'usage est local et mobile (on consulte les repas du quartier depuis son téléphone). La PWA répond à ce besoin sans avoir à développer une vraie app native (hors périmètre).

### 3.2 Backend

#### Python + FastAPI *(modules 1PYT1, 1PYT2, 2PYT1)*
**Rôle** : exposer l'API REST (comptes, repas, inscriptions, notes) et gérer le chat via WebSocket.
**Pourquoi** :
- FastAPI est **asynchrone nativement**, ce qui est idéal pour gérer simultanément des requêtes REST et des connexions WebSocket persistantes (le chat).
- Il génère **automatiquement une documentation interactive** (Swagger / OpenAPI), précieuse pour tester l'API et pour la soutenance.
- Il s'appuie sur le **typage Python** (via Pydantic) pour valider les données entrantes, ce qui réduit les bugs et sécurise l'API.
- Python est le langage central du référentiel (algorithmique, structures de données).
**Alternative écartée** : **Flask** (1PYT2) est plus simple mais synchrone par défaut et moins adapté au temps réel ; **Node.js/Express** (2WEB1) était un candidat sérieux (un seul langage front+back), mais on privilégie Python pour capitaliser sur les modules Python du référentiel et bénéficier du typage Pydantic. **PHP** (1PHP3) est écarté : pertinent comme compétence isolée, mais mélanger les langages backend nuirait à la cohérence du projet.

#### Authentification par JWT
**Rôle** : sécuriser l'API. À la connexion, le serveur émet un **jeton (token)** signé que le client renvoie à chaque requête pour prouver son identité.
**Pourquoi** : standard pour une API REST sans état (stateless), bien adapté à une SPA React. Le serveur n'a pas à stocker de session, ce qui simplifie le déploiement et le scaling.

### 3.3 Base de données

#### PostgreSQL (SQL) *(modules 1BDD3, 2BDD1)*
**Rôle** : stocker toutes les données métier (utilisateurs, repas, inscriptions, notes, messages).
**Pourquoi** : le domaine est **fortement relationnel**. Un repas appartient à un cuisinier, possède plusieurs inscriptions, chaque inscription lie un convive à un repas, chaque note relie deux utilisateurs via un repas. Ces relations s'expriment naturellement avec des clés étrangères et garantissent l'intégrité des données (on ne peut pas inscrire quelqu'un à un repas inexistant). PostgreSQL est robuste, gratuit et standard.
**Alternative écartée** : **MongoDB / NoSQL** (2BDD1) conviendrait mal à des données aussi liées : on perdrait l'intégrité référentielle et on devrait gérer la cohérence à la main. *(Voir §6 : MongoDB reste documenté comme extension possible pour la compétence NoSQL, par exemple pour archiver les messages de chat.)*

#### ORM : SQLAlchemy
**Rôle** : faire le pont entre les objets Python et les tables SQL. On manipule des classes Python plutôt que d'écrire du SQL brut partout.
**Pourquoi** : réduit les erreurs, évite les injections SQL, rend le code plus lisible et portable. C'est l'ORM Python standard, naturellement couplé à FastAPI.

#### Migrations (Alembic)
**Rôle** : versionner l'évolution du schéma de base (ajout d'une colonne, d'une table…) de façon contrôlée et réversible.
**Pourquoi** : indispensable dès qu'on travaille en équipe ou qu'on fait évoluer le modèle ; c'est une bonne pratique professionnelle attendue.

### 3.4 La carte

#### Leaflet + OpenStreetMap
**Rôle** : afficher la carte des repas disponibles avec un marqueur par repas.
**Pourquoi** : **gratuit et sans clé d'API** (contrairement à Google Maps qui est payant au-delà d'un quota et impose une carte bancaire). Leaflet est léger et s'intègre bien à React. On stocke simplement la latitude/longitude de chaque repas en base.

### 3.5 Le chat — choix retenu : WebSocket

#### WebSocket (FastAPI natif)
**Rôle** : permettre un chat de groupe en **temps réel** par repas.
**Pourquoi** : un WebSocket maintient une connexion ouverte entre client et serveur, qui peut « pousser » les nouveaux messages instantanément, sans que le client ait à redemander en boucle. FastAPI gère les WebSockets nativement, donc sans dépendance lourde supplémentaire. C'est aussi une **vraie démonstration technique** pour la soutenance (au-delà du simple CRUD).
**Plan B documenté (polling)** : si le temps manque, on peut se replier sur du *polling* — le front interroge l'API toutes les quelques secondes pour récupérer les nouveaux messages. C'est plus simple à coder mais moins élégant et plus coûteux en requêtes. **À n'utiliser qu'en repli.**

### 3.6 Sécurité *(modules 1SEC2, 3SEC3)*

- **HTTPS** : chiffrement des échanges entre le client et le serveur (obligatoire en production).
- **Hachage des mots de passe** : jamais stockés en clair (algorithme type bcrypt).
- **Bonnes pratiques OWASP** : validation des entrées (assurée en partie par Pydantic), protection contre les injections (assurée en partie par l'ORM), gestion correcte des jetons JWT.
**Pourquoi** : la plateforme manipule des données personnelles (identité, localisation, contraintes alimentaires) ; la sécurité n'est pas optionnelle et fait partie des compétences évaluées.

### 3.7 Versioning *(modules 1GIT1, 2GIT1)*

#### Git
**Rôle** : suivre l'historique du code, travailler par branches, collaborer.
**Pourquoi** : indispensable, et la maîtrise des branches/commits est une compétence du référentiel. Utile aussi pour livrer le projet par étapes.

### 3.8 Conteneurisation *(module 2DCK1)*

#### Docker + docker-compose
**Rôle** : empaqueter le frontend, le backend et la base de données dans des conteneurs, et les lancer ensemble avec une seule commande.
**Pourquoi** : garantit que le projet démarre **à l'identique** sur n'importe quelle machine (« ça marche chez moi » résolu). C'est le palier de déploiement retenu pour le démarrage du projet ; il pose des fondations propres sur lesquelles les extensions B3 (§6) pourront s'appuyer sans tout réécrire.

---

## 4. Récapitulatif de la stack retenue

| Couche | Technologie | Module(s) référentiel |
|---|---|---|
| Interface | React.js, HTML5/CSS3, Bootstrap, PWA | 1WEB3, 2WEB1, 2WEB2 |
| API / Backend | Python + FastAPI, WebSocket, JWT | 1PYT1, 1PYT2, 2PYT1 |
| Base de données | PostgreSQL + SQLAlchemy + Alembic | 1BDD3, 2BDD1 |
| Carte | Leaflet + OpenStreetMap | — |
| Sécurité | HTTPS, bcrypt, OWASP | 1SEC2, 3SEC3 |
| Versioning | Git | 1GIT1, 2GIT1 |
| Déploiement | Docker + docker-compose | 2DCK1 |

---

## 5. Modèle de données (esquisse)

Les principales entités et leurs relations :

- **User** (utilisateur) : id, nom, email, mot de passe haché, contraintes alimentaires, localisation.
- **Meal** (repas) : id, titre, description, date/heure, latitude, longitude, prix par personne, nombre max de convives, allergènes, régimes compatibles, **cuisinier (→ User)**.
- **Registration** (inscription) : id, **convive (→ User)**, **repas (→ Meal)**, statut. *(table d'association entre User et Meal)*
- **Message** (message de chat) : id, contenu, horodatage, **auteur (→ User)**, **repas (→ Meal)**.
- **Rating** (note) : id, valeur, commentaire, **noteur (→ User)**, **noté (→ User)**, **repas (→ Meal)**.

Relations clés : un *User* propose plusieurs *Meals* ; un *Meal* a plusieurs *Registrations* et plusieurs *Messages* ; une *Registration* lie un *User* et un *Meal* ; une *Rating* relie deux *Users* dans le contexte d'un *Meal*.

---

## 6. Évolutions prévues (extensions niveau B3)

Le projet démarre sur la stack ci-dessus (Docker seul). Les éléments suivants sont **prévus comme extensions** pour couvrir l'ensemble des compétences B3, à ajouter une fois la base fonctionnelle stabilisée. Ils sont conçus pour s'ajouter **sans réécrire** l'existant.

- **NoSQL — MongoDB** *(2BDD1)* : archivage des messages de chat ou stockage de logs applicatifs, pour démontrer la compétence NoSQL sur une donnée non-relationnelle adaptée.
- **CI/CD — GitHub Actions** *(3CIC2)* : pipeline automatisé qui lance les tests et construit les images Docker à chaque push.
- **Cloud — AWS / Azure / GCP** *(3CLD3)* : déploiement des conteneurs sur un service managé.
- **Orchestration — Kubernetes** *(3KUB2)* : à présenter comme une **démonstration de compétence** ; pour une app de quartier, c'est techniquement surdimensionné, ce qu'il faut savoir expliquer en soutenance.
- **Monitoring — Prometheus / Grafana / ELK** *(3MON3)* : supervision des métriques et centralisation des logs.
- **Automatisation — Bash / Ansible** *(3AUT1)* et **sauvegarde** *(2SAV1)* : scripts de déploiement et stratégie de backup de la base.

> **Posture de soutenance** : ces extensions ne répondent pas toutes à un *besoin réel* de l'application. Elles démontrent la **maîtrise des compétences** B3. Savoir distinguer « ce dont l'app a besoin » de « ce que je sais faire » est précisément ce qui est valorisé.

---

## 7. Note pour le développement avec Claude Code

Ce document fixe la stack et le périmètre. Pour la phase de développement, l'ordre conseillé est :

1. Mettre en place le squelette : backend FastAPI + PostgreSQL + SQLAlchemy, conteneurisés avec docker-compose.
2. Implémenter l'authentification (inscription, connexion, JWT).
3. Développer le CRUD des repas + inscriptions + calcul de répartition des coûts.
4. Ajouter le frontend React (liste, détail, formulaires) consommant l'API.
5. Intégrer la carte (Leaflet).
6. Ajouter le chat WebSocket.
7. Ajouter le système de notation.
8. Soigner la sécurité (HTTPS, OWASP) et la PWA.
9. *(Extensions B3 du §6, par paliers.)*

Construire et valider chaque étape avant de passer à la suivante évite d'accumuler des erreurs difficiles à isoler.
