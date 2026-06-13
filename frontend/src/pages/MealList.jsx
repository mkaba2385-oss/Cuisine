import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client.js'

// Quelques émojis "plat" pour illustrer joliment chaque carte (choisi selon l'id).
const PLATS = ['🍲', '🥘', '🍝', '🥗', '🍛', '🍜', '🫕', '🥙']
const platEmoji = (id) => PLATS[id % PLATS.length]

// Définition des filtres et de leur critère d'appartenance.
const FILTRES = [
  { key: 'tous', label: 'Tous', match: () => true },
  { key: 'mes', label: 'Mes repas', match: (m) => m.est_cuisinier },           // repas que je cuisine
  { key: 'inscrit', label: 'Inscrit', match: (m) => m.est_inscrit },           // repas où je suis convive
  { key: 'dispo', label: 'Disponibles', match: (m) => !m.est_cuisinier && !m.est_inscrit && !m.complet },
]

// Page liste des repas : récupère les repas depuis l'API et les affiche en cartes,
// avec un filtre Tous / Mes repas / Disponibles.
export default function MealList() {
  const [meals, setMeals] = useState([])
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(true)
  const [filtre, setFiltre] = useState('tous')

  useEffect(() => {
    api.get('/meals')
      .then((res) => setMeals(res.data))
      .catch(() => setError('Impossible de charger les repas.'))
      .finally(() => setLoading(false))
  }, [])

  // Nombre de repas par filtre (pour les compteurs des onglets).
  const compte = useMemo(() => {
    const c = {}
    for (const f of FILTRES) c[f.key] = meals.filter(f.match).length
    return c
  }, [meals])

  const critere = FILTRES.find((f) => f.key === filtre).match
  const visibles = meals.filter(critere)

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

      {/* Filtre segmenté */}
      {!error && meals.length > 0 && (
        <div className="ce-segmented mb-4">
          {FILTRES.map((f) => (
            <button
              key={f.key}
              type="button"
              className={`ce-seg ${filtre === f.key ? 'active' : ''}`}
              onClick={() => setFiltre(f.key)}
            >
              {f.label}
              <span className="ce-seg-count">{compte[f.key]}</span>
            </button>
          ))}
        </div>
      )}

      {/* Aucun repas du tout */}
      {meals.length === 0 && !error && (
        <div className="card text-center p-5">
          <div style={{ fontSize: '2.5rem' }}>🍽️</div>
          <h5 className="mt-2">Aucun repas pour le moment</h5>
          <p className="text-muted mb-3">Soyez le premier à proposer un repas à partager !</p>
          <div><Link to="/meals/new" className="btn btn-primary">Proposer un repas</Link></div>
        </div>
      )}

      {/* Aucun repas pour le filtre sélectionné */}
      {meals.length > 0 && visibles.length === 0 && (
        <div className="card text-center p-4 text-muted">
          {filtre === 'mes' && "Vous n'avez proposé aucun repas pour l'instant."}
          {filtre === 'inscrit' && "Vous n'êtes inscrit à aucun repas pour l'instant."}
          {filtre === 'dispo' && 'Aucun repas disponible à rejoindre pour le moment.'}
        </div>
      )}

      <div className="row g-4">
        {visibles.map((m) => (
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
