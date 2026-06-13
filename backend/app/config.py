"""
Configuration centralisée de l'application.

Principe clé : AUCUN secret ni paramètre n'est écrit "en dur" dans le code.
Tout vient de variables d'environnement (fournies par docker-compose / .env).
pydantic-settings lit ces variables, les valide et les type automatiquement.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # env_file=".env" : utile pour lancer hors Docker. En Docker, les variables
    # sont injectées directement par docker-compose et ont la priorité.
    # extra="ignore" : on ignore les variables d'env non déclarées ici.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # --- Paramètres de connexion PostgreSQL (lus depuis l'environnement) ---
    # pydantic-settings est insensible à la casse : POSTGRES_USER -> postgres_user
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "db"      # "db" = nom du service PostgreSQL dans docker-compose
    postgres_port: int = 5432

    # --- Paramètres JWT (authentification) ---
    # La clé secrète signe les jetons : elle DOIT rester secrète et venir de l'env.
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"           # Algorithme de signature du jeton
    access_token_expire_minutes: int = 60  # Durée de validité d'un jeton (minutes)

    # --- CORS : origines autorisées à appeler l'API (le frontend) ---
    # Le navigateur bloque par défaut les appels d'une origine vers une autre ;
    # on liste donc explicitement l'origine du frontend (liste séparée par des virgules).
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def database_url(self) -> str:
        """URL de connexion SQLAlchemy construite à partir des variables d'env.

        Format : postgresql+psycopg2://user:password@host:port/dbname
        """
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


# Instance unique importée partout dans l'application.
settings = Settings()
