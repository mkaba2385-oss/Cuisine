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
