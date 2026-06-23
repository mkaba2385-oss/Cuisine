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
