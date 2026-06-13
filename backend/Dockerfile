# --- Image Docker du backend FastAPI ---

# Image de base officielle Python, version "slim" (légère).
FROM python:3.12-slim

# Dossier de travail à l'intérieur du conteneur.
WORKDIR /app

# Bonnes pratiques Python en conteneur :
# - PYTHONDONTWRITEBYTECODE : ne pas générer de fichiers .pyc
# - PYTHONUNBUFFERED : afficher les logs immédiatement (pas de buffer)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# On copie d'abord SEULEMENT requirements.txt puis on installe :
# tant que les dépendances ne changent pas, Docker réutilise ce cache
# et ne réinstalle pas tout à chaque modification du code.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# On copie ensuite le reste du code du backend.
COPY . .

# Port exposé par l'API.
EXPOSE 8000

# Commande de démarrage : Uvicorn sert l'application FastAPI (app.main:app).
# host 0.0.0.0 pour être joignable depuis l'extérieur du conteneur.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
