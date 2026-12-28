from functools import lru_cache

from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings() -> Settings:
    return Settings() # pyright: ignore[reportCallIssue]


settings = get_settings()
