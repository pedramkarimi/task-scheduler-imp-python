# config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
import os
from pathlib import Path

APP_ENV = os.getenv("APP_ENV", "dev")
BASE_DIR = Path(__file__).resolve().parents[2]  
ENV_FILE = BASE_DIR / f".env.{APP_ENV}"

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str

    
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    )



    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE)
    )

settings = Settings()
