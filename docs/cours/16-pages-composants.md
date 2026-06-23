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
