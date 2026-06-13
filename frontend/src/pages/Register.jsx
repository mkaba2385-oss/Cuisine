import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

// Page d'inscription : crée le compte, puis connecte automatiquement l'utilisateur.
export default function Register() {
  const { register, login } = useAuth()
  const navigate = useNavigate()
  const [nom, setNom] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    try {
      await register({ nom, email, password })
      await login(email, password)   // connexion automatique après inscription
      navigate('/meals')
    } catch (err) {
      const detail = err.response?.data?.detail
      // Le détail peut être une chaîne (erreur métier) ou une liste (validation).
      setError(typeof detail === 'string' ? detail : 'Inscription impossible (vérifiez vos informations)')
    }
  }

  return (
    <div className="ce-auth">
      <div className="ce-auth-card">
        <div className="ce-auth-logo">🍲</div>
        <h2 className="text-center mb-1">Rejoignez le quartier</h2>
        <p className="text-center text-muted mb-4">Créez votre compte en quelques secondes.</p>
        {error && <div className="alert alert-danger">{error}</div>}
        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Nom</label>
            <input type="text" className="form-control" value={nom}
              onChange={(e) => setNom(e.target.value)} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Email</label>
            <input type="email" className="form-control" value={email}
              onChange={(e) => setEmail(e.target.value)} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Mot de passe</label>
            <input type="password" className="form-control" value={password}
              onChange={(e) => setPassword(e.target.value)} required minLength={8} />
            <div className="form-text">Au moins 8 caractères.</div>
          </div>
          <button className="btn btn-primary w-100" type="submit">Créer mon compte</button>
        </form>
        <p className="mt-4 mb-0 text-center text-muted">
          Déjà inscrit ? <Link to="/login">Connectez-vous</Link>
        </p>
      </div>
    </div>
  )
}
