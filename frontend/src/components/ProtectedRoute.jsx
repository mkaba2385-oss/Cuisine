import { Navigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

// Garde de route : si l'utilisateur n'a pas de jeton, on le renvoie vers /login.
export default function ProtectedRoute({ children }) {
  const { token } = useAuth()
  if (!token) {
    return <Navigate to="/login" replace />
  }
  return children
}
