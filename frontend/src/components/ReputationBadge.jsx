import { useEffect, useState } from 'react'
import api from '../api/client.js'

// Petit badge affichant la réputation d'un utilisateur (note moyenne + nb d'avis).
export default function ReputationBadge({ userId }) {
  const [rep, setRep] = useState(null)

  useEffect(() => {
    api.get(`/users/${userId}/reputation`).then((r) => setRep(r.data)).catch(() => {})
  }, [userId])

  if (!rep) return null
  if (rep.nombre_avis === 0) {
    return <span className="badge bg-secondary">Pas encore d'avis</span>
  }
  return (
    <span className="badge bg-warning text-dark">
      ★ {rep.note_moyenne} ({rep.nombre_avis} avis)
    </span>
  )
}
