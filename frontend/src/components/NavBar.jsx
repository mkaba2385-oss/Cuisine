import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

// Barre de navigation simple (Bootstrap). Affiche des liens différents
// selon que l'utilisateur est connecté ou non.
export default function NavBar() {
  const { token, user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-dark">
      <div className="container">
        <Link className="navbar-brand" to="/">🍲 CuisineEnsemble</Link>

        <div className="navbar-nav me-auto">
          {token && <Link className="nav-link" to="/meals">Repas</Link>}
          {token && <Link className="nav-link" to="/map">Carte</Link>}
          {token && <Link className="nav-link" to="/meals/new">Proposer un repas</Link>}
        </div>

        <div className="navbar-nav align-items-lg-center">
          {token ? (
            <>
              <span className="navbar-text text-light me-3">
                Bonjour {user ? user.nom : ''}
              </span>
              <button className="btn btn-outline-light btn-sm" onClick={handleLogout}>
                Déconnexion
              </button>
            </>
          ) : (
            <>
              <Link className="nav-link" to="/login">Connexion</Link>
              <Link className="nav-link" to="/register">Inscription</Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}
