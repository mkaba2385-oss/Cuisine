// Correctif classique des icônes Leaflet avec un bundler (Vite).
// Par défaut, Leaflet va chercher les images de marqueur à des chemins qui
// n'existent pas après le build. On importe donc explicitement les images et on
// les déclare comme icônes par défaut. (Fichier importé une fois là où on a des cartes.)
import L from 'leaflet'
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'

delete L.Icon.Default.prototype._getIconUrl
L.Icon.Default.mergeOptions({
  iconRetinaUrl: markerIcon2x,
  iconUrl: markerIcon,
  shadowUrl: markerShadow,
})
