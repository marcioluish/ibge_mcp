import pytest
from pydantic import ValidationError

from ibge_mcp.settings import Settings


def test_defaults_are_safe_for_local_dev() -> None:
    settings = Settings(_env_file=None)  # ignore any developer .env file

    assert settings.environment == "local"
    assert settings.log_level == "INFO"


def test_env_vars_override_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("IBGE_MCP_ENVIRONMENT", "production")
    monkeypatch.setenv("IBGE_MCP_LOG_LEVEL", "DEBUG")

    settings = Settings(_env_file=None)

    assert settings.environment == "production"
    assert settings.log_level == "DEBUG"


def test_invalid_value_fails_fast(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("IBGE_MCP_ENVIRONMENT", "banana")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
