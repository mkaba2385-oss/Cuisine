import { Link, NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

// Barre de navigation moderne (claire, translucide). Affiche des liens
// différents selon que l'utilisateur est connecté ou non.
export default function NavBar() {
  const { token, user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  // Initiale affichée dans l'avatar.
  const initiale = user?.nom ? user.nom.charAt(0).toUpperCase() : '?'

  return (
    <nav className="navbar navbar-expand-lg ce-navbar sticky-top">
      <div className="container">
        <Link className="navbar-brand" to="/">
          <span className="ce-brand-badge">🍲</span>
          CuisineEnsemble
        </Link>

        <div className="navbar-nav me-auto ms-lg-3 flex-row gap-1">
          {token && <NavLink className="nav-link" to="/meals">Repas</NavLink>}
          {token && <NavLink className="nav-link" to="/map">Carte</NavLink>}
          {token && <NavLink className="nav-link" to="/meals/new">Proposer</NavLink>}
        </div>

        <div className="navbar-nav flex-row align-items-center gap-2">
          {token ? (
            <>
              <span className="ce-userchip">
                <span className="ce-avatar">{initiale}</span>
                {user ? user.nom : ''}
              </span>
              <button className="btn btn-outline-primary btn-sm" onClick={handleLogout}>
                Déconnexion
              </button>
            </>
          ) : (
            <>
              <NavLink className="nav-link" to="/login">Connexion</NavLink>
              <Link className="btn btn-primary btn-sm" to="/register">Inscription</Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}
