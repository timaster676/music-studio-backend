"""Application configuration."""

from pydantic_settings import BaseSettings
from functools import lru_cache


@lru_cache()
def get_settings() -> "Settings":
    return Settings()


class Settings(BaseSettings):
    APP_NAME: str = "Music Studio Marketplace"
    DEBUG: bool = False
    DATABASE_URL: str = "sqlite+aiosqlite:///./data.db"
    SECRET_KEY: str = "change-me-in-production-use-a-secure-random-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30 * 24 * 60  # 30 days
    REFRESH_TOKEN_EXPIRE_DAYS: int = 90
    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173", "http://2.26.66.234", "https://belwork31.ru"]

    class Config:
        env_file = ".env"


settings = get_settings()
