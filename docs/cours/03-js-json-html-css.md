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
