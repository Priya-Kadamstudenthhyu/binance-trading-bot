from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Application settings managed by pydantic.
    Automatically loads from environment variables or a .env file.
    """
    BINANCE_API_KEY: str = "mock_key"
    BINANCE_API_SECRET: str = "mock_secret"
    TESTNET: bool = True
    LOG_LEVEL: str = "INFO"
    MOCK_MODE: bool = False

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

# Global settings instance
settings = Settings()
