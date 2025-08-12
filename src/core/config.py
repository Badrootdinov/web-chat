from functools import lru_cache

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "web-chat"
    DATABASE_URL: str = "postgresql+asyncpg://amin:my_super_password@localhost:5433/fast_api"
    DEBUG: bool = True
    TIME_ZONE: str = "Europe/Moscow"
    class Config:
        env_file = ".env"

    USE_CORS_MIDDLEWARE: bool = True
    USE_TIMER_MIDDLEWARE: bool = False
    USE_KEYCLOAK_MIDDLEWARE: bool = False
    CORS_ALLOW_ORIGIN_LIST: str = "*"
@lru_cache()
def settings() -> Settings:
    return Settings()
