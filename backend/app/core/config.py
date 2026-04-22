from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Dealer Content Operations API"
    api_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/dealer_content"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")


settings = Settings()
