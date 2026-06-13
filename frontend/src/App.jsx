import { Routes, Route, Navigate } from 'react-router-dom'

import NavBar from './components/NavBar.jsx'
import ProtectedRoute from './components/ProtectedRoute.jsx'
import Login from './pages/Login.jsx'
import Register from './pages/Register.jsx'
import MealList from './pages/MealList.jsx'
import MealDetail from './pages/MealDetail.jsx'
import MealCreate from './pages/MealCreate.jsx'
import MapPage from './pages/MapPage.jsx'
import UserProfile from './pages/UserProfile.jsx'

// Composant racine : barre de navigation + déclaration des routes (pages).
export default function App() {
  return (
    <>
      <NavBar />
      <div className="container py-4">
        <Routes>
          {/* Page d'accueil -> redirige vers la liste des repas. */}
          <Route path="/" element={<Navigate to="/meals" replace />} />

          {/* Pages publiques. */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Pages protégées : accessibles seulement si connecté. */}
          <Route path="/meals" element={<ProtectedRoute><MealList /></ProtectedRoute>} />
          <Route path="/map" element={<ProtectedRoute><MapPage /></ProtectedRoute>} />
          <Route path="/meals/new" element={<ProtectedRoute><MealCreate /></ProtectedRoute>} />
          <Route path="/meals/:id" element={<ProtectedRoute><MealDetail /></ProtectedRoute>} />
          <Route path="/users/:id" element={<ProtectedRoute><UserProfile /></ProtectedRoute>} />
        </Routes>
      </div>
    </>
  )
}
