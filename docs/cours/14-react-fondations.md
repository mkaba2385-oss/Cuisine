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
