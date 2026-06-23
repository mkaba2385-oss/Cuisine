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

