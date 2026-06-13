import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client.js'

// Quelques émojis "plat" pour illustrer joliment chaque carte (choisi selon l'id).
const PLATS = ['🍲', '🥘', '🍝', '🥗', '🍛', '🍜', '🫕', '🥙']
const platEmoji = (id) => PLATS[id % PLATS.length]

// Page liste des repas : récupère les repas depuis l'API et les affiche en cartes.
export default function MealList() {
  const [meals, setMeals] = useState([])
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api.get('/meals')
      .then((res) => setMeals(res.data))
      .catch(() => setError('Impossible de charger les repas.'))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <p className="text-muted">Chargement…</p>

  return (
    <div>
      <div className="ce-page-head">
        <div>
          <h2 className="mb-0">Repas du quartier</h2>
          <p className="ce-subtitle">Découvrez les repas à partager près de chez vous.</p>
        </div>
        <Link to="/meals/new" className="btn btn-success">+ Proposer un repas</Link>
      </div>

      {error && <div className="alert alert-danger">{error}</div>}
      {meals.length === 0 && !error && (
        <div className="card text-center p-5">
          <div style={{ fontSize: '2.5rem' }}>🍽️</div>
          <h5 className="mt-2">Aucun repas pour le moment</h5>
          <p className="text-muted mb-3">Soyez le premier à proposer un repas à partager !</p>
          <div><Link to="/meals/new" className="btn btn-primary">Proposer un repas</Link></div>
        </div>
      )}

      <div className="row g-4">
        {meals.map((m) => (
          <div className="col-md-6 col-lg-4" key={m.id}>
            <Link to={`/meals/${m.id}`} className="text-decoration-none">
              <div className="card ce-meal-card h-100">
                <div className="ce-cover-wrap">
                  <div className="ce-cover">
                    <span className="ce-price-pill">{m.prix_par_personne} € / pers.</span>
                  </div>
                  <span className="ce-cover-emoji">{platEmoji(m.id)}</span>
                  {/* Badge de statut de l'utilisateur, en haut à gauche du bandeau. */}
                  {m.est_cuisinier ? (
                    <span className="ce-status-badge ce-status-cook">👨‍🍳 Votre repas</span>
                  ) : m.est_inscrit ? (
                    <span className="ce-status-badge ce-status-in">✓ Inscrit</span>
                  ) : m.complet ? (
                    <span className="ce-status-badge ce-status-full">Complet</span>
                  ) : null}
                </div>
                <div className="card-body d-flex flex-column pt-4">
                  <h5 className="card-title mb-1">{m.titre}</h5>
                  <p className="text-muted small mb-2">
                    {new Date(m.date_heure).toLocaleString('fr-FR', {
                      weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit',
                    })}
                  </p>
                  <div className="mt-auto d-flex flex-wrap gap-2">
                    <span className="badge bg-secondary">
                      👥 {m.nombre_inscrits}/{m.nombre_max_convives} inscrits
                    </span>
                    {m.regimes_compatibles?.slice(0, 2).map((r) => (
                      <span key={r} className="badge bg-success">{r}</span>
                    ))}
                  </div>
                </div>
              </div>
            </Link>
          </div>
        ))}
      </div>
    </div>
  )
}
