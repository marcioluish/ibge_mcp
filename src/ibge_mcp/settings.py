"""Typed application settings, read from environment variables.

Every value can be overridden with an env var prefixed by ``IBGE_MCP_`` (e.g.
``IBGE_MCP_LOG_LEVEL=DEBUG``) or a local ``.env`` file. Invalid values fail at startup,
not in the middle of a request. See learning/concepts/configuration.md.
"""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="IBGE_MCP_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # unrelated vars in .env must not crash the app
    )

    app_name: str = "ibge_mcp"
    environment: Literal["local", "test", "production"] = "local"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Build settings once per process (reading env/.env on every call would be wasteful)."""
    return Settings()
