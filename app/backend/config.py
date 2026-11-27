from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# app/backend/config.py -> raiz do projeto (onde fica o .env)
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    secret_key: SecretStr
    algoritmo: str = "HS256"
    access_token_expire_minutes: int = 30


config = Config()  # Carregado do arquivo .env
