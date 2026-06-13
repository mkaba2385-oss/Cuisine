import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'

// Styles Bootstrap (framework CSS) importés une seule fois, globalement.
import 'bootstrap/dist/css/bootstrap.min.css'
// Styles Leaflet (indispensables au bon affichage des cartes).
import 'leaflet/dist/leaflet.css'
// Notre thème maison, APRÈS Bootstrap pour le surcharger (look moderne).
import './styles/theme.css'

import App from './App.jsx'
import { AuthProvider } from './context/AuthContext.jsx'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    {/* BrowserRouter : active la navigation par URL (pages). */}
    <BrowserRouter>
      {/* AuthProvider : rend l'état de connexion disponible partout. */}
      <AuthProvider>
        <App />
      </AuthProvider>
    </BrowserRouter>
  </React.StrictMode>,
)
