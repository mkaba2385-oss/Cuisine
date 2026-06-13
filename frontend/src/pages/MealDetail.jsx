import { useEffect, useState, useCallback } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import api from '../api/client.js'
import { useAuth } from '../context/AuthContext.jsx'
import Chat from '../components/Chat.jsx'
import ReputationBadge from '../components/ReputationBadge.jsx'
import RatingSection from '../components/RatingSection.jsx'

// Page détail d'un repas : infos, convives, répartition des coûts,
// et bouton s'inscrire / se désinscrire selon la situation de l'utilisateur.
export default function MealDetail() {
  const { id } = useParams()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [meal, setMeal] = useState(null)
  const [error, setError] = useState(null)

  const load = useCallback(() => {
    api.get(`/meals/${id}`)
      .then((res) => setMeal(res.data))
      .catch(() => setError('Repas introuvable.'))
  }, [id])

  useEffect(() => { load() }, [load])

  if (error) return <div className="alert alert-danger">{error}</div>
  if (!meal) return <p>Chargement…</p>

  const isCook = user && meal.cuisinier_id === user.id
  const isRegistered = user && meal.convives.some((c) => c.id === user.id)
  const isPast = new Date(meal.date_heure) < new Date()  // repas déjà passé ?

  const handleRegister = async () => {
    setError(null)
    try { await api.post(`/meals/${id}/register`); load() }
    catch (err) { setError(err.response?.data?.detail || 'Inscription impossible.') }
  }
  const handleUnregister = async () => {
    setError(null)
    try { await api.delete(`/meals/${id}/register`); load() }
    catch (err) { setError(err.response?.data?.detail || 'Désinscription impossible.') }
  }
  const handleDelete = async () => {
    if (!window.confirm('Supprimer définitivement ce repas ?')) return
    try { await api.delete(`/meals/${id}`); navigate('/meals') }
    catch (err) { setError(err.response?.data?.detail || 'Suppression impossible.') }
  }

  const r = meal.repartition

  return (
    <div>
      <button className="btn btn-link ps-0" onClick={() => navigate('/meals')}>← Retour à la liste</button>

      <div className="d-flex justify-content-between align-items-start">
        <h2>{meal.titre}</h2>
        {meal.complet && <span className="badge bg-danger">Complet</span>}
      </div>
      <p className="text-muted">{new Date(meal.date_heure).toLocaleString('fr-FR')}</p>
      <p>
        Proposé par <Link to={`/users/${meal.cuisinier.id}`}>{meal.cuisinier.nom}</Link>{' '}
        <ReputationBadge userId={meal.cuisinier.id} />
      </p>
      {meal.description && <p>{meal.description}</p>}

      {error && <div className="alert alert-danger">{error}</div>}

      <div className="row">
        {/* Informations du repas */}
        <div className="col-md-6 mb-3">
          <div className="card h-100">
            <div className="card-body">
              <h5 className="card-title">Informations</h5>
              <ul className="list-unstyled mb-0">
                <li><strong>Prix :</strong> {meal.prix_par_personne} € / personne</li>
                <li><strong>Places :</strong> {meal.nombre_inscrits} / {meal.nombre_max_convives} ({meal.places_restantes} restantes)</li>
                <li><strong>Allergènes :</strong> {meal.allergenes?.length ? meal.allergenes.join(', ') : '—'}</li>
                <li><strong>Régimes :</strong> {meal.regimes_compatibles?.length ? meal.regimes_compatibles.join(', ') : '—'}</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Répartition des coûts */}
        <div className="col-md-6 mb-3">
          <div className="card h-100 border-primary">
            <div className="card-body">
              <h5 className="card-title">Répartition des coûts</h5>
              <ul className="list-unstyled mb-2">
                <li><strong>Inscrits :</strong> {r.nombre_inscrits}</li>
                <li><strong>Contribution par convive :</strong> {r.contribution_par_convive} €</li>
                <li><strong>Coût total collecté :</strong> {r.cout_total} €</li>
              </ul>
              <small className="text-muted">
                Montant indicatif — aucun paiement n'est traité par la plateforme.
              </small>
            </div>
          </div>
        </div>
      </div>

      {/* Liste des convives */}
      <div className="card mb-3">
        <div className="card-body">
          <h5 className="card-title">Convives inscrits</h5>
          {meal.convives.length === 0 ? (
            <p className="text-muted mb-0">Aucun inscrit pour l'instant.</p>
          ) : (
            <ul className="mb-0">
              {meal.convives.map((c) => (
                <li key={c.id}>
                  <Link to={`/users/${c.id}`}>{c.nom}</Link>{' '}
                  <ReputationBadge userId={c.id} />
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      {/* Actions selon la situation de l'utilisateur */}
      {isCook ? (
        <div className="alert alert-info d-flex justify-content-between align-items-center">
          <span>Vous êtes le cuisinier de ce repas.</span>
          <button className="btn btn-danger btn-sm" onClick={handleDelete}>Supprimer le repas</button>
        </div>
      ) : isRegistered ? (
        <button className="btn btn-warning" onClick={handleUnregister}>Se désinscrire</button>
      ) : (
        <button className="btn btn-primary" onClick={handleRegister} disabled={meal.complet}>
          {meal.complet ? 'Repas complet' : "S'inscrire à ce repas"}
        </button>
      )}

      {/* Notation : repas passé + participant (cuisinier ou convive inscrit). */}
      {isPast && (isCook || isRegistered) && <RatingSection meal={meal} />}

      {/* Chat réservé aux participants (cuisinier ou convive inscrit). */}
      {(isCook || isRegistered) && <Chat mealId={meal.id} />}
    </div>
  )
}
