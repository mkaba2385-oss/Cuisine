"""
Point d'entrée de l'API CuisineEnsemble.

Configure l'application FastAPI : CORS, en-têtes de sécurité, et routeurs.
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import auth, meals, chat, ratings, users

# L'objet "app" est l'application FastAPI lancée par Uvicorn (voir Dockerfile).
app = FastAPI(
    title="CuisineEnsemble API",
    version="0.1.0",
    description="API de la plateforme de repas partagés de quartier.",
)

# CORS : autorise UNIQUEMENT l'origine du frontend (liste depuis l'environnement),
# et seulement les méthodes/en-têtes réellement utilisés. On n'utilise pas de
# cookies (auth par jeton Bearer), donc allow_credentials reste à False.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.middleware("http")
async def security_headers(request: Request, call_next):
    """Ajoute des en-têtes de sécurité de base à chaque réponse (OWASP)."""
    response = await call_next(request)
    # Empêche le navigateur de "deviner" le type de contenu (anti-MIME-sniffing).
    response.headers["X-Content-Type-Options"] = "nosniff"
    # Interdit l'inclusion de l'API dans une iframe (anti-clickjacking).
    response.headers["X-Frame-Options"] = "DENY"
    # Ne divulgue pas l'URL de provenance vers d'autres sites.
    response.headers["Referrer-Policy"] = "no-referrer"
    # Restreint les API sensibles du navigateur.
    response.headers["Permissions-Policy"] = "geolocation=(self), microphone=(), camera=()"
    # NB : HSTS (Strict-Transport-Security) n'a de sens que derrière HTTPS ;
    # il est ajouté par le reverse proxy en production (voir doc §9).
    return response

# Enregistrement des routeurs (regroupements de routes par domaine).
app.include_router(auth.router)
app.include_router(meals.router)
app.include_router(chat.router)
app.include_router(ratings.router)
app.include_router(users.router)


@app.get("/health", tags=["Système"])
def health():
    """Route de santé (health check).

    Renvoie {"status": "ok"} si le serveur fonctionne. Pratique pour les
    tests manuels, et plus tard pour Docker / le monitoring.
    """
    return {"status": "ok"}
