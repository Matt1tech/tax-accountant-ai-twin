from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )

    app_name: str = "Tax Accountant AI Twin"
    app_version: str = "0.1.0"
    app_env: str = "development"
    log_level: str = "INFO"

    ollama_base_url: str
    ollama_chat_model: str
    ollama_embedding_model: str

    qdrant_path: str = "data/qdrant"
    qdrant_collection: str = "tax_documents"

    langsmith_tracing: bool = False
    langsmith_api_key: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()