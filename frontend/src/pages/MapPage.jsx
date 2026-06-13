import { useEffect, useState } from 'react'
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import { Link } from 'react-router-dom'
import api from '../api/client.js'
import '../leafletIcons.js'

// Position par défaut si la géolocalisation est indisponible (Paris).
const DEFAULT_CENTER = [48.8566, 2.3522]

// Page carte : un marqueur par repas, centrée sur l'utilisateur si possible.
export default function MapPage() {
  const [meals, setMeals] = useState([])
  const [center, setCenter] = useState(DEFAULT_CENTER)
  const [ready, setReady] = useState(false)

  // Récupère les repas depuis l'API.
  useEffect(() => {
    api.get('/meals').then((res) => setMeals(res.data)).catch(() => {})
  }, [])

  // Demande la position de l'utilisateur ; sinon on garde la position par défaut.
  useEffect(() => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (pos) => { setCenter([pos.coords.latitude, pos.coords.longitude]); setReady(true) },
        () => setReady(true),          // refus / erreur -> position par défaut
        { timeout: 5000 },
      )
    } else {
      setReady(true)
    }
  }, [])

  // On attend la résolution de la géolocalisation avant de fixer le centre initial.
  if (!ready) return <p>Localisation en cours…</p>

  return (
    <div>
      <h2 className="mb-3">Carte des repas</h2>
      <MapContainer center={center} zoom={13} style={{ height: '70vh', width: '100%' }}>
        {/* Fond de carte OpenStreetMap (gratuit, sans clé d'API). */}
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        {meals.map((m) => (
          <Marker key={m.id} position={[m.latitude, m.longitude]}>
            <Popup>
              <strong>{m.titre}</strong><br />
              {new Date(m.date_heure).toLocaleString('fr-FR')}<br />
              {m.prix_par_personne} € / personne<br />
              <Link to={`/meals/${m.id}`}>Voir le détail →</Link>
            </Popup>
          </Marker>
        ))}
      </MapContainer>
      {meals.length === 0 && (
        <p className="text-muted mt-2">Aucun repas à afficher pour le moment.</p>
      )}
    </div>
  )
}
