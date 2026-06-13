import { useEffect, useState } from 'react'
import api from '../api/client.js'
import { useAuth } from '../context/AuthContext.jsx'

// Formulaire pour noter une personne précise (cible).
function RatingForm({ mealId, cible, onDone }) {
  const [valeur, setValeur] = useState(5)
  const [commentaire, setCommentaire] = useState('')
  const [error, setError] = useState(null)

  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    try {
      await api.post(`/meals/${mealId}/ratings`, {
        note_id: cible.id,
        valeur: Number(valeur),
        commentaire: commentaire || null,
      })
      onDone()
    } catch (err) {
      setError(err.response?.data?.detail || 'Notation impossible.')
    }
  }

  return (
    <form onSubmit={submit} className="border rounded p-2 mb-2">
      <div className="fw-bold mb-1">Noter {cible.nom}</div>
      {error && <div className="text-danger small mb-1">{error}</div>}
      <div className="d-flex gap-2 align-items-center">
        <select
          className="form-select form-select-sm"
          style={{ width: 'auto' }}
          value={valeur}
          onChange={(e) => setValeur(e.target.value)}
        >
          {[5, 4, 3, 2, 1].map((n) => <option key={n} value={n}>{n} ★</option>)}
        </select>
        <input
          className="form-control form-control-sm"
          placeholder="Commentaire (optionnel)"
          value={commentaire}
          onChange={(e) => setCommentaire(e.target.value)}
        />
        <button className="btn btn-sm btn-primary" type="submit">Envoyer</button>
      </div>
    </form>
  )
}

// Section de notation, affichée uniquement pour un repas passé et un participant.
// - le cuisinier note les convives ; un convive note le cuisinier.
export default function RatingSection({ meal }) {
  const { user } = useAuth()
  const [ratings, setRatings] = useState([])

  const load = () =>
    api.get(`/meals/${meal.id}/ratings`).then((r) => setRatings(r.data)).catch(() => {})

  useEffect(() => { load() }, [meal.id])

  const isCook = user && meal.cuisinier_id === user.id
  // Personnes que l'utilisateur peut noter.
  const cibles = isCook ? meal.convives : [meal.cuisinier]
  // Personnes déjà notées par l'utilisateur (pour bloquer les doublons côté UI).
  const dejaNotes = new Set(
    ratings.filter((r) => r.noteur.id === user?.id).map((r) => r.note.id),
  )

  return (
    <div className="card mt-4">
      <div className="card-header">⭐ Notations — ce repas est passé</div>
      <div className="card-body">
        {cibles.length === 0 ? (
          <p className="text-muted mb-0">Personne à noter pour ce repas.</p>
        ) : (
          cibles.map((c) =>
            dejaNotes.has(c.id) ? (
              <div key={c.id} className="text-success mb-2">✓ Vous avez déjà noté {c.nom}.</div>
            ) : (
              <RatingForm key={c.id} mealId={meal.id} cible={c} onDone={load} />
            ),
          )
        )}
      </div>
    </div>
  )
}
