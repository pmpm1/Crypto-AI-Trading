from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./crypto_ai_dev.db"
    stock_api_provider: str = "alpha_vantage"
    alpha_vantage_api_key: str = ""
    finnhub_api_key: str = ""
    openai_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
