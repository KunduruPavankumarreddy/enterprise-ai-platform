from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    OPENAI_API_KEY: str

    MODEL_NAME: str = "gpt-5.5"

    TEMPERATURE: float = 0.0

    MAX_RETRIES: int = 3

    REQUEST_TIMEOUT: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()