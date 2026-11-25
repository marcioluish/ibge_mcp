---
title: Configuration with pydantic-settings (twelve-factor)
summary: Settings are a typed Pydantic model filled from IBGE_MCP_* env vars or a local .env file; invalid values fail at startup. Access them through get_settings().
tags: [configuration, pydantic-settings, twelve-factor, secrets]
related_code: [src/ibge_mcp/settings.py, .env.example, tests/unit/test_settings.py]
status: living
last_verified: 2026-11-25
---

# Configuration

## What it is
The **twelve-factor app** methodology says config (anything that changes between environments:
URLs, credentials, log level, model id) belongs in **environment variables**, not in code.
**pydantic-settings** turns env vars into a typed, validated Pydantic object.

## Why we use it here
- The same Docker image runs locally, in CI and in "production" with different env vars.
- Typos and invalid values fail **at startup** ("fail fast"), not at 3 a.m. in a request.
- Secrets never live in the code, which is essential because the repo is public.

## How we use it (patterns in this repo)
```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="IBGE_MCP_", env_file=".env", extra="ignore")
    environment: Literal["local", "test", "production"] = "local"
```
- **Prefix** `IBGE_MCP_`: `environment` is read from `IBGE_MCP_ENVIRONMENT`. It avoids clashes with other tools' vars.
- **Priority** (highest first): arguments passed to `Settings(...)` → real environment variables →
  `.env` file → defaults in the class.
- **`Literal[...]`** restricts values: `IBGE_MCP_ENVIRONMENT=banana` raises `ValidationError` at startup.
- **`extra="ignore"`**: other variables in `.env` (later: Postgres, AWS) don't crash this model.
- **`get_settings()` with `@lru_cache`**: built once per process. Code always calls `get_settings()`
  and never instantiates `Settings()` directly (tests are the exception).
- **`.env` vs `.env.example`**: `.env` holds your real local values and is git-ignored. `.env.example`
  is committed and documents every variable. Create yours with `cp .env.example .env`.

## Gotchas
- Tests pass `Settings(_env_file=None)` so a developer's `.env` can't change test results.
- `@lru_cache` means changing env vars *after* the first `get_settings()` call has no effect; call
  `get_settings.cache_clear()` if a test needs that.
- Secrets will use `SecretStr` (it hides the value in logs and reprs) once we have any.

## Learn more
- https://docs.pydantic.dev/latest/concepts/pydantic_settings/
- https://12factor.net/config
