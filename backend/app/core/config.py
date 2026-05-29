from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Crypto AI Assistant"
    database_url: str = "postgresql+psycopg://crypto:crypto@db:5432/crypto_ai"
    coingecko_base_url: str = "https://api.coingecko.com/api/v3"
    coingecko_api_key: str | None = None
    cryptopanic_base_url: str = "https://cryptopanic.com/api/v1"
    cryptopanic_api_key: str | None = None
    cors_origins: str = "http://localhost:5173,http://localhost:3000"
    default_paper_balance: float = 100000.0

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
