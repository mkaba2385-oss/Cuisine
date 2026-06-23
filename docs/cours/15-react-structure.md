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
