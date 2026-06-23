## Module 11 — Le temps réel : WebSocket et le chat de groupe

Jusqu'ici, notre application a fonctionné sur un principe simple : le navigateur **pose une question** (une requête HTTP) et le serveur **répond** une fois. C'est parfait pour s'inscrire, lister des repas ou noter un plat. Mais imagine maintenant le chat d'un repas « CuisineEnsemble » : Alice écrit « J'apporte le dessert ! » et Bob, déjà connecté, doit voir ce message **apparaître tout seul**, sans recharger sa page. Le modèle question-réponse de HTTP ne sait pas faire ça. C'est tout l'objet de ce module.

### La limite de HTTP

> 💡 **Concept**
> **HTTP** est un protocole « à sens unique et ponctuel » : le client parle, le serveur répond, puis la connexion se ferme. Le serveur ne peut **jamais** prendre l'initiative de parler au client.

**Analogie.** HTTP, c'est comme envoyer une lettre par la poste. Tu poses une question dans l'enveloppe, tu reçois une réponse quelques jours plus tard, puis le facteur repart. Si tu veux des nouvelles, tu dois renvoyer une lettre. Le facteur ne sonnera jamais spontanément à ta porte pour te dire « tiens, un nouveau message vient d'arriver ».

**Pourquoi c'est un problème pour le chat.** Pour un chat, on voudrait que le serveur **pousse** les nouveaux messages vers tous les participants dès qu'ils arrivent. Avec HTTP, la seule solution serait que chaque navigateur redemande « y a-t-il du nouveau ? » toutes les deux secondes (on appelle ça le *polling*). C'est lourd, lent, et ça gaspille des ressources.

### La solution : WebSocket

> 💡 **Concept**
> Un **WebSocket** est un **canal permanent et bidirectionnel** entre le navigateur et le serveur. Une fois ouvert, il reste ouvert : les deux côtés peuvent s'envoyer des messages **à tout moment**, dans les deux sens.

**Analogie.** Si HTTP est une lettre, le WebSocket est un **appel téléphonique**. Une fois la ligne établie, vous parlez tous les deux librement, aussi longtemps que vous voulez, sans raccrocher entre chaque phrase.

#### Le handshake (la poignée de main)

Un WebSocket ne tombe pas du ciel : il **commence** par une requête HTTP normale qui demande poliment « est-ce qu'on peut transformer cette connexion en canal permanent ? ». Si le serveur accepte, la connexion HTTP est « promue » en WebSocket. C'est le **handshake** : la poignée de main de départ qui ouvre la ligne téléphonique.

#### Les salles (une par repas)

Chaque repas a son propre chat. On ne veut pas qu'un message du repas n°7 arrive chez les participants du repas n°12. On organise donc les connexions en **salles** (*rooms*) : une salle par repas, identifiée par `meal_id`.

#### La diffusion (broadcast)

Quand un message arrive dans une salle, le serveur le **rediffuse à tous** les participants connectés de cette salle. C'est le **broadcast** : un seul message reçu, plusieurs envois.

#### La persistance

Le canal téléphonique ne garde aucune trace. Si Carla se connecte une heure plus tard, elle veut quand même lire ce qui s'est dit avant. On **enregistre** donc chaque message en base de données. À l'ouverture du chat, le navigateur récupère d'abord l'historique via une requête HTTP classique.

### L'historique des messages (HTTP classique)

Avant même d'ouvrir le WebSocket, on charge les anciens messages. C'est une route HTTP normale.

```python
@router.get("/meals/{meal_id}/messages", response_model=list[MessageRead])
def get_history(meal_id, db=Depends(get_db), current_user=Depends(get_current_user)):
    meal = db.get(Meal, meal_id)                      # on cherche le repas
    if meal is None: raise HTTPException(404, "Repas introuvable")
    if not is_participant(db, meal, current_user.id): # vérification de sécurité
        raise HTTPException(403, "Réservé aux participants")
    # on renvoie tous les messages du repas, triés par date croissante
    return db.query(Message).filter(Message.repas_id == meal_id).order_by(Message.horodatage).all()
```

On vérifie d'abord que le repas existe (sinon `404`), puis que l'utilisateur en est bien **participant** (sinon `403`). Pas question de lire les conversations d'un repas auquel on n'est pas inscrit. On renvoie ensuite les messages triés par `horodatage`, du plus ancien au plus récent.

### Le gestionnaire de connexions

```python
class ConnectionManager:
    def __init__(self): self.rooms: dict[int, list[WebSocket]] = {}
    async def connect(self, meal_id, websocket): self.rooms.setdefault(meal_id, []).append(websocket)
    def disconnect(self, meal_id, websocket): ...  # retire la connexion, supprime la salle si vide
    async def broadcast(self, meal_id, message):
        for websocket in list(self.rooms.get(meal_id, [])): await websocket.send_json(message)
manager = ConnectionManager()
```

`rooms` est un **dictionnaire** : la clé est l'`meal_id`, la valeur est la **liste des connexions ouvertes** dans cette salle.

- `connect` ajoute une connexion à la salle. `setdefault(meal_id, [])` veut dire : « s'il n'y a pas encore de salle pour ce repas, crée-en une vide, puis ajoute la connexion ».
- `disconnect` retire une connexion quand quelqu'un part, et supprime la salle si elle est devenue vide (ménage).
- `broadcast` parcourt **toutes** les connexions de la salle et envoie le message à chacune. C'est le cœur de la diffusion.

> ⚠️ **Piège courant**
> Dans `broadcast`, on écrit `list(self.rooms.get(meal_id, []))` : on fait une **copie** de la liste avant de la parcourir. Pourquoi ? Parce qu'une connexion peut se fermer pendant l'envoi, ce qui modifierait la liste en plein parcours. Parcourir une liste qu'on modifie en même temps provoque des bugs.

### Le jeton JWT passé dans l'URL

Pour les routes HTTP, on envoie le jeton dans l'en-tête `Authorization: Bearer ...`. Mais le WebSocket du navigateur a une **limitation technique** : il **n'autorise pas** d'ajouter cet en-tête à l'ouverture.

> ⚠️ **Piège courant**
> On ne peut pas mettre le jeton dans `Authorization` pour un WebSocket côté navigateur. On le passe donc en **paramètre d'URL** : `?token=...`. C'est la solution standard, mais ça veut dire qu'il faut utiliser **HTTPS/WSS** en production pour que l'URL (et donc le jeton) soit chiffrée sur le réseau.

### La route WebSocket : les 4 étapes

```python
@router.websocket("/ws/meals/{meal_id}/chat")
async def chat(websocket, meal_id, token: str = ""):
    db = SessionLocal()
    try:
        user = None
        try:
            payload = decode_access_token(token)        # on lit le jeton de l'URL
            sub = payload.get("sub")
            if sub is not None: user = db.get(User, int(sub))
        except jwt.PyJWTError: user = None              # jeton invalide => pas d'utilisateur
        meal = db.get(Meal, meal_id)
        # ÉTAPE 1 : authentifier AVANT d'accepter
        if user is None or meal is None or not is_participant(db, meal, user.id):
            await websocket.close(code=4403); return    # on refuse poliment
        user_id, user_nom = user.id, user.nom
    finally: db.close()
    # ÉTAPE 2 : accepter + rejoindre la salle
    await websocket.accept()
    await manager.connect(meal_id, websocket)
    try:
        # ÉTAPE 3 : boucle de réception + persistance
        while True:
            data = await websocket.receive_json()
            contenu = (data or {}).get("contenu", "").strip()
            if not contenu: continue                    # on ignore les messages vides
            db = SessionLocal()
            try:
                message = Message(contenu=contenu, auteur_id=user_id, repas_id=meal_id)
                db.add(message); db.commit(); db.refresh(message)
                charge = {"id": message.id, "contenu": message.contenu,
                          "horodatage": message.horodatage.isoformat(),
                          "auteur": {"id": user_id, "nom": user_nom}}
            finally: db.close()
            # ÉTAPE 4 : diffuser à toute la salle
            await manager.broadcast(meal_id, charge)
    except WebSocketDisconnect:
        manager.disconnect(meal_id, websocket)          # le client est parti
```

**Étape 1 — authentifier avant d'accepter.** On décode le jeton, on retrouve l'utilisateur, on vérifie le repas et la participation. Tout ça **avant** `accept()`. Si quelque chose cloche, on ferme avec le code `4403` (un « interdit » côté WebSocket) et on s'arrête. On ne laisse jamais un inconnu entrer dans la salle.

**Étape 2 — accepter et rejoindre.** `accept()` valide officiellement le handshake. Puis `manager.connect` ajoute la connexion à la salle du repas.

**Étape 3 — la boucle.** `while True` tourne tant que la ligne est ouverte. `receive_json()` **attend** un message du client. On nettoie le contenu, on ignore les vides, puis on **enregistre** le message en base. On prépare ensuite la `charge` : un petit dictionnaire avec l'id, le texte, la date (en texte ISO) et l'auteur.

**Étape 4 — diffuser.** On envoie la `charge` à tous les participants de la salle. Tout le monde voit le message instantanément.

Quand le client ferme l'onglet, `receive_json()` lève `WebSocketDisconnect`, qu'on attrape pour retirer proprement la connexion.

### async / await : ne pas bloquer la ligne

> 💡 **Concept**
> `async` et `await` permettent au serveur de gérer **plusieurs conversations en même temps**. Quand le code « attend » (par exemple un message qui n'arrive pas encore), `await` rend la main pour s'occuper des autres connexions au lieu de rester bloqué.

**Analogie.** Un seul serveur de restaurant peut s'occuper de dix tables : pendant qu'une table réfléchit au menu, il va servir une autre table. `await`, c'est ce moment où il « laisse réfléchir » une table sans rester planté devant.

### Pourquoi le chat ouvre ses propres `SessionLocal`

Les routes HTTP reçoivent leur session via `Depends(get_db)`, qui l'ouvre et la ferme automatiquement pour **une** requête. Mais une connexion WebSocket reste ouverte **très longtemps** (des minutes, des heures). Garder une même session de base de données ouverte tout ce temps serait une mauvaise idée : la session deviendrait « périmée » et monopoliserait une connexion à la base.

> ✅ **À retenir**
> Le chat ouvre une session courte avec `SessionLocal()` **juste pour l'authentification au départ**, puis **une nouvelle session à chaque message** à enregistrer, refermée aussitôt dans le `finally`. Une session = une opération courte, jamais une connexion qui dort.

### ✅ Ce qu'il faut retenir

- **HTTP** est ponctuel et à sens unique : le serveur ne peut pas parler spontanément au client.
- **WebSocket** ouvre un canal **permanent et bidirectionnel**, démarré par un **handshake**.
- On organise les connexions en **salles**, une par repas (`meal_id`).
- La **diffusion (broadcast)** renvoie chaque message à tous les participants de la salle.
- Les messages sont **persistés** en base pour pouvoir charger l'historique plus tard.
- Le jeton JWT passe en **paramètre d'URL (`?token=`)** car le WebSocket navigateur n'autorise pas l'en-tête `Authorization`.
- Les 4 étapes : **authentifier avant d'accepter → accepter + rejoindre → boucle réception + persistance → diffuser**.
- `async`/`await` permettent de gérer plusieurs conversations sans blocage.
- Le chat ouvre des **sessions courtes** (`SessionLocal`) car la connexion vit longtemps.

### 📝 Exercices de révision

> 📝 **Exercice**
> Explique avec tes propres mots la différence entre HTTP (la lettre) et WebSocket (le téléphone). Donne un exemple concret tiré de « CuisineEnsemble » où chacun est le bon choix.

> 📝 **Exercice**
> Dans la route WebSocket, pourquoi vérifie-t-on l'authentification **avant** d'appeler `websocket.accept()` et non après ? Que se passerait-il si on inversait l'ordre ?

> 📝 **Exercice**
> Dessine sur papier le schéma d'une salle avec trois participants. Alice envoie « Bonjour ». Trace les flèches : que reçoit le serveur, et à qui renvoie-t-il le message via `broadcast` ?

> 📝 **Exercice**
> Pourquoi le code fait-il `list(self.rooms.get(meal_id, []))` plutôt que de parcourir directement la liste ? Décris un scénario où l'absence de cette copie causerait un bug.
