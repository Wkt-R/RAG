from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://prawo:prawo@localhost:5432/prawo"
    eli_base_url: str = "https://api.sejm.gov.pl/eli"


@lru_cache
def get_settings() -> Settings:
    return Settings()
