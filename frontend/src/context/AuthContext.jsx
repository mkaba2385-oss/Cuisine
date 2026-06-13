import { createContext, useContext, useEffect, useState } from 'react'
import api from '../api/client'

// Contexte d'authentification : rend le jeton et l'utilisateur courant
// accessibles partout dans l'application (sans les passer de parent en enfant).
const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  // Le jeton est conservé dans localStorage pour survivre au rechargement de page.
  const [token, setToken] = useState(() => localStorage.getItem('token'))
  const [user, setUser] = useState(null)

  // Récupère le profil de l'utilisateur connecté (route protégée /auth/me).
  const fetchMe = async () => {
    const res = await api.get('/auth/me')
    setUser(res.data)
  }

  // Au chargement (ou si le token change), on récupère le profil si on a un token.
  useEffect(() => {
    if (token && !user) {
      fetchMe().catch(() => logout())
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token])

  const register = async (data) => {
    await api.post('/auth/register', data)
  }

  const login = async (email, password) => {
    const res = await api.post('/auth/login', { email, password })
    const newToken = res.data.access_token
    localStorage.setItem('token', newToken)
    setToken(newToken)
    await fetchMe()
  }

  const logout = () => {
    localStorage.removeItem('token')
    setToken(null)
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ token, user, register, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

// Petit hook pratique pour consommer le contexte : const { user } = useAuth()
export function useAuth() {
  return useContext(AuthContext)
}
