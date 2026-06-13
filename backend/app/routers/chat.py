"""
Chat en temps réel par repas, via les WebSockets natifs de FastAPI.

Principe :
- chaque repas a sa propre "salle" (room) ; les participants y échangent en direct ;
- chaque message reçu est PERSISTÉ dans la table Message, puis DIFFUSÉ à tous les
  participants connectés à ce repas ;
- l'historique est chargé à l'ouverture via une route REST (/meals/{id}/messages) ;
- seuls les PARTICIPANTS (cuisinier + convives inscrits) ont accès au chat.

Note d'authentification : l'API WebSocket du navigateur ne permet pas d'envoyer
d'en-tête "Authorization". On transmet donc le jeton JWT en paramètre d'URL
(?token=...), validé exactement comme pour les routes REST.
"""

import jwt
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    WebSocket,
    WebSocketDisconnect,
)
from sqlalchemy.orm import Session

from app.database import get_db, SessionLocal
from app.dependencies import get_current_user
from app.models import User, Meal, Message
from app.participants import is_participant
from app.security import decode_access_token
from app.schemas.message import MessageRead

router = APIRouter(tags=["Chat"])


# --- Historique (REST) ---

@router.get("/meals/{meal_id}/messages", response_model=list[MessageRead])
def get_history(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Renvoie l'historique des messages d'un repas (participants seulement)."""
    meal = db.get(Meal, meal_id)
    if meal is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Repas introuvable")
    if not is_participant(db, meal, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Réservé aux participants du repas",
        )
    return (
        db.query(Message)
        .filter(Message.repas_id == meal_id)
        .order_by(Message.horodatage)
        .all()
    )


# --- Gestionnaire des connexions WebSocket (une "salle" par repas) ---

class ConnectionManager:
    """Garde en mémoire les connexions actives, regroupées par repas (meal_id)."""

    def __init__(self):
        self.rooms: dict[int, list[WebSocket]] = {}

    async def connect(self, meal_id: int, websocket: WebSocket):
        self.rooms.setdefault(meal_id, []).append(websocket)

    def disconnect(self, meal_id: int, websocket: WebSocket):
        connexions = self.rooms.get(meal_id)
        if connexions and websocket in connexions:
            connexions.remove(websocket)
            if not connexions:
                del self.rooms[meal_id]

    async def broadcast(self, meal_id: int, message: dict):
        """Envoie un message à tous les participants connectés à ce repas."""
        for websocket in list(self.rooms.get(meal_id, [])):
            await websocket.send_json(message)


manager = ConnectionManager()


# --- Chat en direct (WebSocket) ---

@router.websocket("/ws/meals/{meal_id}/chat")
async def chat(websocket: WebSocket, meal_id: int, token: str = ""):
    """Connexion WebSocket dédiée au chat d'un repas."""
    # 1) Authentification + contrôle d'accès AVANT d'accepter la connexion.
    db = SessionLocal()
    try:
        user = None
        try:
            payload = decode_access_token(token)
            sub = payload.get("sub")
            if sub is not None:
                user = db.get(User, int(sub))
        except jwt.PyJWTError:
            user = None

        meal = db.get(Meal, meal_id)
        # Jeton invalide, repas inexistant, ou non-participant -> refus.
        if user is None or meal is None or not is_participant(db, meal, user.id):
            await websocket.close(code=4403)  # refus (handshake rejeté)
            return

        user_id, user_nom = user.id, user.nom
    finally:
        db.close()

    # 2) Connexion acceptée : on rejoint la salle du repas.
    await websocket.accept()
    await manager.connect(meal_id, websocket)
    try:
        while True:
            data = await websocket.receive_json()
            contenu = (data or {}).get("contenu", "").strip()
            if not contenu:
                continue

            # 3) Persistance du message en base.
            db = SessionLocal()
            try:
                message = Message(contenu=contenu, auteur_id=user_id, repas_id=meal_id)
                db.add(message)
                db.commit()
                db.refresh(message)
                charge = {
                    "id": message.id,
                    "contenu": message.contenu,
                    "horodatage": message.horodatage.isoformat(),
                    "auteur": {"id": user_id, "nom": user_nom},
                }
            finally:
                db.close()

            # 4) Diffusion en direct à tous les participants connectés.
            await manager.broadcast(meal_id, charge)
    except WebSocketDisconnect:
        manager.disconnect(meal_id, websocket)
