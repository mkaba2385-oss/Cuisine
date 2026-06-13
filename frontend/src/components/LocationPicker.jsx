import { useEffect, useState } from 'react'
import { MapContainer, TileLayer, Marker, useMapEvents, useMap } from 'react-leaflet'
import '../leafletIcons.js'

// Position par défaut de la carte (Paris) tant qu'aucun lieu n'est choisi.
const DEFAULT_CENTER = [48.8566, 2.3522]

// Sous-composant : capte les clics sur la carte pour poser le point.
function ClickHandler({ onPick }) {
  useMapEvents({
    click(e) {
      onPick(e.latlng.lat, e.latlng.lng)
    },
  })
  return null
}

// Sous-composant : recentre la carte quand la position change (après recherche).
function Recenter({ position }) {
  const map = useMap()
  useEffect(() => {
    if (position) map.setView(position, 15)
  }, [position, map])
  return null
}

/**
 * Sélecteur de lieu pour le formulaire de création de repas.
 * L'utilisateur définit le lieu par une ADRESSE (géocodée) ou en CLIQUANT sur la
 * carte. On remonte au parent (lat, lon) via onChange. Géocodage : Nominatim
 * (OpenStreetMap), gratuit et sans clé d'API.
 */
export default function LocationPicker({ lat, lon, onChange }) {
  const [address, setAddress] = useState('')
  const [error, setError] = useState(null)
  const position = lat != null && lon != null ? [lat, lon] : null

  // Adresse -> coordonnées (géocodage direct).
  const search = async () => {
    setError(null)
    if (!address.trim()) return
    try {
      const url = `https://nominatim.openstreetmap.org/search?format=json&limit=1&q=${encodeURIComponent(address)}`
      const res = await fetch(url, { headers: { 'Accept-Language': 'fr' } })
      const data = await res.json()
      if (!data.length) {
        setError('Adresse introuvable.')
        return
      }
      onChange(parseFloat(data[0].lat), parseFloat(data[0].lon))
    } catch {
      setError('Erreur lors de la recherche d\'adresse.')
    }
  }

  // Clic sur la carte -> coordonnées, et on retrouve l'adresse (géocodage inverse).
  const handlePick = async (la, lo) => {
    onChange(la, lo)
    try {
      const url = `https://nominatim.openstreetmap.org/reverse?format=json&lat=${la}&lon=${lo}`
      const res = await fetch(url, { headers: { 'Accept-Language': 'fr' } })
      const data = await res.json()
      if (data.display_name) setAddress(data.display_name)
    } catch {
      /* on ignore : le point est posé même sans adresse retrouvée */
    }
  }

  return (
    <div>
      <div className="input-group mb-2">
        <input
          className="form-control"
          placeholder="Rechercher une adresse (ex. 10 rue de Rivoli, Paris)"
          value={address}
          onChange={(e) => setAddress(e.target.value)}
          onKeyDown={(e) => { if (e.key === 'Enter') { e.preventDefault(); search() } }}
        />
        <button type="button" className="btn btn-outline-secondary" onClick={search}>
          Rechercher
        </button>
      </div>
      {error && <div className="text-danger small mb-2">{error}</div>}

      <MapContainer
        center={position || DEFAULT_CENTER}
        zoom={position ? 15 : 12}
        style={{ height: '300px', width: '100%' }}
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        <ClickHandler onPick={handlePick} />
        <Recenter position={position} />
        {position && <Marker position={position} />}
      </MapContainer>

      <div className="form-text">
        Cliquez sur la carte ou recherchez une adresse pour définir le lieu.{' '}
        {position
          ? `Coordonnées : ${lat.toFixed(5)}, ${lon.toFixed(5)}`
          : 'Aucun lieu sélectionné pour l\'instant.'}
      </div>
    </div>
  )
}
