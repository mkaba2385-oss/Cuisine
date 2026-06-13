import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api/client.js'
import LocationPicker from '../components/LocationPicker.jsx'

// Formulaire de création d'un repas. L'utilisateur connecté en devient le cuisinier.
export default function MealCreate() {
  const navigate = useNavigate()
  const [form, setForm] = useState({
    titre: '',
    description: '',
    date_heure: '',
    latitude: null,
    longitude: null,
    prix_par_personne: '',
    nombre_max_convives: '',
    allergenes: '',
    regimes_compatibles: '',
  })
  const [error, setError] = useState(null)

  const update = (champ) => (e) => setForm({ ...form, [champ]: e.target.value })

  // Appelé par le sélecteur de lieu (carte / adresse géocodée).
  const setLocation = (latitude, longitude) =>
    setForm((f) => ({ ...f, latitude, longitude }))

  // Transforme "gluten, lactose" en ["gluten", "lactose"] (ou null si vide).
  const toList = (texte) => {
    const items = texte.split(',').map((s) => s.trim()).filter(Boolean)
    return items.length ? items : null
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    // Le lieu est obligatoire : on vérifie qu'un point a bien été défini.
    if (form.latitude == null || form.longitude == null) {
      setError('Veuillez définir le lieu du repas (recherche d\'adresse ou clic sur la carte).')
      return
    }
    try {
      const payload = {
        titre: form.titre,
        description: form.description || null,
        date_heure: form.date_heure,
        latitude: form.latitude,
        longitude: form.longitude,
        prix_par_personne: parseFloat(form.prix_par_personne),
        nombre_max_convives: parseInt(form.nombre_max_convives, 10),
        allergenes: toList(form.allergenes),
        regimes_compatibles: toList(form.regimes_compatibles),
      }
      const res = await api.post('/meals', payload)
      navigate(`/meals/${res.data.id}`)
    } catch (err) {
      const detail = err.response?.data?.detail
      setError(typeof detail === 'string' ? detail : 'Création impossible (vérifiez les champs).')
    }
  }

  return (
    <div className="row justify-content-center">
      <div className="col-md-7">
        <h2 className="mb-3">Proposer un repas</h2>
        {error && <div className="alert alert-danger">{error}</div>}
        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Titre</label>
            <input className="form-control" value={form.titre} onChange={update('titre')} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Description</label>
            <textarea className="form-control" rows="2" value={form.description} onChange={update('description')} />
          </div>
          <div className="mb-3">
            <label className="form-label">Date et heure</label>
            <input type="datetime-local" className="form-control" value={form.date_heure} onChange={update('date_heure')} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Lieu du repas</label>
            <LocationPicker lat={form.latitude} lon={form.longitude} onChange={setLocation} />
          </div>
          <div className="row">
            <div className="col mb-3">
              <label className="form-label">Prix par personne (€)</label>
              <input type="number" step="0.01" min="0" className="form-control" value={form.prix_par_personne} onChange={update('prix_par_personne')} required />
            </div>
            <div className="col mb-3">
              <label className="form-label">Nombre max de convives</label>
              <input type="number" min="1" className="form-control" value={form.nombre_max_convives} onChange={update('nombre_max_convives')} required />
            </div>
          </div>
          <div className="mb-3">
            <label className="form-label">Allergènes <span className="text-muted">(séparés par des virgules)</span></label>
            <input className="form-control" placeholder="gluten, lactose" value={form.allergenes} onChange={update('allergenes')} />
          </div>
          <div className="mb-3">
            <label className="form-label">Régimes compatibles <span className="text-muted">(séparés par des virgules)</span></label>
            <input className="form-control" placeholder="végétarien, halal" value={form.regimes_compatibles} onChange={update('regimes_compatibles')} />
          </div>
          <button className="btn btn-success w-100" type="submit">Créer le repas</button>
        </form>
      </div>
    </div>
  )
}
