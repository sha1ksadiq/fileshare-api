from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    google_client_id: str
    google_client_secret: str
    session_secret: str
    jwt_secret: str
    database_url: str


settings = Settings()