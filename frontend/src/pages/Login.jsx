import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

// Page de connexion : récupère un JWT puis redirige vers la liste des repas.
export default function Login() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    try {
      await login(email, password)
      navigate('/meals')
    } catch (err) {
      setError(err.response?.data?.detail || 'Échec de la connexion')
    }
  }

  return (
    <div className="ce-auth">
      <div className="ce-auth-card">
        <div className="ce-auth-logo">🍲</div>
        <h2 className="text-center mb-1">Bon retour !</h2>
        <p className="text-center text-muted mb-4">Connectez-vous pour rejoindre un repas.</p>
        {error && <div className="alert alert-danger">{error}</div>}
        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Email</label>
            <input type="email" className="form-control" value={email}
              onChange={(e) => setEmail(e.target.value)} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Mot de passe</label>
            <input type="password" className="form-control" value={password}
              onChange={(e) => setPassword(e.target.value)} required />
          </div>
          <button className="btn btn-primary w-100" type="submit">Se connecter</button>
        </form>
        <p className="mt-4 mb-0 text-center text-muted">
          Pas encore de compte ? <Link to="/register">Inscrivez-vous</Link>
        </p>
      </div>
    </div>
  )
}
