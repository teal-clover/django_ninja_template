from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # `.env.prod` takes priority over `.env`
        env_file=(".env/django.env", ".env/postgres.env")
    )

    SECRET_KEY: str
    DEBUG: bool = False

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"

    CLERK_SECRET_KEY: str
    JWT_KEY: str
    AUTHORIZED_DOMAINS: list[str] = []

    OPENAI_API_KEY: str


def get_settings() -> Settings:
    """Get the settings for the application."""
    return Settings()  # ty:ignore[missing-argument]
