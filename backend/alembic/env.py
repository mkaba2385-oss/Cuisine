"""
Environnement d'exécution d'Alembic.

Rôle de ce fichier :
- récupérer l'URL de la base depuis nos variables d'environnement (jamais en dur),
- déclarer les métadonnées (Base.metadata) pour permettre l'autogénération
  future des migrations à partir des modèles SQLAlchemy.
"""

from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# Import de notre configuration et de la Base ORM de l'application.
from app.config import settings
from app.database import Base

# Importer le package des modèles enregistre toutes les tables sur Base.metadata,
# ce qui permet l'autogénération des migrations (--autogenerate).
from app import models  # noqa: F401

# Objet de configuration Alembic (lit alembic.ini).
config = context.config

# On injecte l'URL de connexion construite à partir des variables d'environnement.
config.set_main_option("sqlalchemy.url", settings.database_url)

# Configuration des logs définie dans alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Métadonnées cibles : permettront "alembic revision --autogenerate" plus tard,
# une fois que des modèles auront été ajoutés (étapes suivantes).
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Migrations en mode 'offline' : génère le SQL sans connexion active."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Migrations en mode 'online' : se connecte réellement à la base."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
