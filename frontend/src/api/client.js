import axios from 'axios'

// URL de l'API lue depuis la variable d'environnement (jamais en dur).
const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Instance axios partagée par toute l'application.
const api = axios.create({ baseURL: apiUrl })

// Intercepteur : ajoute automatiquement le jeton JWT à chaque requête,
// pour que les routes protégées reçoivent l'en-tête "Authorization: Bearer ...".
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api
