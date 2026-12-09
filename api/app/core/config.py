"""Configuration de l'API, lue uniquement dans les variables d'environnement (FT-8)."""

from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "API L'Afterlife"
    database_url: str
    # Domaines autorisés à appeler l'API, séparés par des virgules.
    # En production : uniquement l'URL de l'interface.
    cors_origins: str = "http://localhost:8080"

    @field_validator("database_url")
    @classmethod
    def use_psycopg_driver(cls, url: str) -> str:
        # Scalingo fournit une URL "postgres://", SQLAlchemy attend "postgresql+psycopg://".
        for prefix in ("postgres://", "postgresql://"):
            if url.startswith(prefix):
                return "postgresql+psycopg://" + url.removeprefix(prefix)
        return url

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
