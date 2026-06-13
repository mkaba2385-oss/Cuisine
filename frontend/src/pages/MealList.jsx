import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client.js'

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

  if (loading) return <p>Chargement…</p>

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h2>Repas du quartier</h2>
        <Link to="/meals/new" className="btn btn-success">+ Proposer un repas</Link>
      </div>

      {error && <div className="alert alert-danger">{error}</div>}
      {meals.length === 0 && !error && (
        <p className="text-muted">Aucun repas pour le moment. Soyez le premier à en proposer un !</p>
      )}

      <div className="row">
        {meals.map((m) => (
          <div className="col-md-4 mb-3" key={m.id}>
            <div className="card h-100 shadow-sm">
              <div className="card-body d-flex flex-column">
                <h5 className="card-title">{m.titre}</h5>
                <p className="card-text text-muted mb-1">
                  {new Date(m.date_heure).toLocaleString('fr-FR')}
                </p>
                <p className="card-text mb-3">
                  <strong>{m.prix_par_personne} €</strong> / personne · {m.nombre_max_convives} places
                </p>
                <Link to={`/meals/${m.id}`} className="btn btn-outline-primary btn-sm mt-auto">
                  Voir le détail
                </Link>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
