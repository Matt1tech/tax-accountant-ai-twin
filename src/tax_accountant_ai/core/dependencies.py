from functools import lru_cache

from tax_accountant_ai.core.config import Settings, get_settings


@lru_cache
def get_app_settings() -> Settings:
    """Return the application settings."""

    return get_settings()