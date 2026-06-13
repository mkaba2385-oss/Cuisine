import { useEffect, useRef, useState } from 'react'
import api from '../api/client.js'
import { useAuth } from '../context/AuthContext.jsx'

// URL de base de l'API ; on en dérive l'URL WebSocket (http -> ws, https -> wss).
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const WS_BASE = API_URL.replace(/^http/, 'ws')

// Composant de chat en temps réel pour un repas (affiché dans la page détail).
export default function Chat({ mealId }) {
  const { token, user } = useAuth()
  const [messages, setMessages] = useState([])
  const [text, setText] = useState('')
  const [connected, setConnected] = useState(false)
  const wsRef = useRef(null)
  const bottomRef = useRef(null)

  useEffect(() => {
    // 1) Charger l'historique des messages (route REST, participants seulement).
    api.get(`/meals/${mealId}/messages`)
      .then((res) => setMessages(res.data))
      .catch(() => {})

    // 2) Ouvrir la connexion WebSocket (jeton transmis en paramètre d'URL).
    const ws = new WebSocket(`${WS_BASE}/ws/meals/${mealId}/chat?token=${token}`)
    wsRef.current = ws
    ws.onopen = () => setConnected(true)
    ws.onclose = () => setConnected(false)
    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data)
      // Anti-doublon : on ignore un message déjà présent (id identique).
      setMessages((prev) => (prev.some((m) => m.id === msg.id) ? prev : [...prev, msg]))
    }

    // Fermeture propre de la connexion au démontage du composant.
    return () => ws.close()
  }, [mealId, token])

  // Fait défiler vers le dernier message à chaque nouveau message.
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const send = (e) => {
    e.preventDefault()
    const contenu = text.trim()
    if (!contenu || wsRef.current?.readyState !== WebSocket.OPEN) return
    wsRef.current.send(JSON.stringify({ contenu }))
    setText('')
    // On n'ajoute pas le message localement : il reviendra via la diffusion serveur.
  }

  return (
    <div className="card mt-4">
      <div className="card-header d-flex justify-content-between align-items-center">
        <span>💬 Chat du repas</span>
        <span className={`badge ${connected ? 'bg-success' : 'bg-secondary'}`}>
          {connected ? 'En ligne' : 'Hors ligne'}
        </span>
      </div>
      <div className="card-body" style={{ maxHeight: '300px', overflowY: 'auto' }}>
        {messages.length === 0 ? (
          <p className="text-muted mb-0">Aucun message. Lancez la conversation !</p>
        ) : (
          messages.map((m) => {
            const moi = user && m.auteur.id === user.id
            return (
              <div key={m.id} className={`mb-2 d-flex ${moi ? 'justify-content-end' : ''}`}>
                <div className={`p-2 rounded ${moi ? 'bg-primary text-white' : 'bg-light'}`} style={{ maxWidth: '75%' }}>
                  <div className="small fw-bold">{moi ? 'Moi' : m.auteur.nom}</div>
                  <div>{m.contenu}</div>
                  <div className="small text-end" style={{ opacity: 0.7 }}>
                    {new Date(m.horodatage).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })}
                  </div>
                </div>
              </div>
            )
          })
        )}
        <div ref={bottomRef} />
      </div>
      <div className="card-footer">
        <form onSubmit={send} className="d-flex gap-2">
          <input
            className="form-control"
            placeholder="Votre message…"
            value={text}
            onChange={(e) => setText(e.target.value)}
            disabled={!connected}
          />
          <button className="btn btn-primary" type="submit" disabled={!connected}>
            Envoyer
          </button>
        </form>
      </div>
    </div>
  )
}
