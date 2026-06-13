import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import api from '../api/client.js'

// Page profil d'un utilisateur : réputation (note moyenne + avis) et avis reçus.
export default function UserProfile() {
  const { id } = useParams()
  const [profile, setProfile] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    api.get(`/users/${id}`).then((r) => setProfile(r.data)).catch(() => setError('Profil introuvable.'))
  }, [id])

  if (error) return <div className="alert alert-danger">{error}</div>
  if (!profile) return <p>Chargement…</p>

  return (
    <div>
      <h2>{profile.nom}</h2>
      <p className="fs-5">
        {profile.nombre_avis === 0 ? (
          <span className="text-muted">Pas encore d'avis</span>
        ) : (
          <span>
            ★ {profile.note_moyenne} / 5{' '}
            <span className="text-muted">({profile.nombre_avis} avis)</span>
          </span>
        )}
      </p>

      <h5 className="mt-4">Avis reçus</h5>
      {profile.avis_recus.length === 0 ? (
        <p className="text-muted">Aucun avis pour l'instant.</p>
      ) : (
        <ul className="list-group">
          {profile.avis_recus.map((a) => (
            <li key={a.id} className="list-group-item">
              <strong>{a.valeur} ★</strong> par {a.noteur.nom}
              {a.commentaire && <div className="text-muted">« {a.commentaire} »</div>}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
