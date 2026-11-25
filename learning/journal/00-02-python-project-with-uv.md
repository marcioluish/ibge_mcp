---
title: "00-02 – Python project with uv: FastAPI app, settings, tests, quality gates"
summary: Created the brdata package with uv (Python 3.14), a minimal FastAPI app (app factory, typed settings, /livez and /readyz), unit and API tests, and quality gates (ruff, mypy --strict, pre-commit, Makefile).
tags: [uv, fastapi, pydantic-settings, testing, ruff, mypy, pre-commit]
related_code: [pyproject.toml, uv.lock, src/brdata/, tests/, Makefile, .pre-commit-config.yaml, .gitignore, .env.example, .editorconfig]
status: append-only
date: 2026-11-04
---

# 00-02 – Python project with uv

## Goal
A tiny but *complete* Python project: it installs reproducibly, runs, is tested, and is guarded by
lint and type checks. Docker (00-04) and CI (00-05) will reuse exactly these commands.

## What we built
- **uv project** `brdata` (src layout): `pyproject.toml`, `uv.lock`, `.python-version` (3.14).
- **App** (`src/brdata/`):
  - `settings.py`: `Settings` (pydantic-settings, `BRDATA_*` env vars) + cached `get_settings()`.
  - `health/router.py`: `GET /livez` and `GET /readyz` returning a typed `HealthStatus`.
  - `main.py`: `create_app()`, the app factory and composition root.
  - `__init__.py`: `__version__` read from the installed package metadata.
- **Tests:** `tests/unit/test_settings.py` (defaults, env override, fail-fast validation) and
  `tests/api/test_health.py` (both probes + OpenAPI), with the in-process `client` fixture in `tests/conftest.py`.
  Result: 6 passed, 100% coverage.
- **Quality gates:** ruff (lint + format), mypy `--strict`, pre-commit hooks, `Makefile`.
- **Hygiene:** `.gitignore` (secrets, `data/`, caches), `.env.example`, `.editorconfig`.

## Why this way
- **Package named `brdata`, not `fastapi`**: a package called `fastapi` would shadow the library itself.
- **Python 3.14 managed by uv** rather than 3.15 (only a month old) or the system Python (an older patch
  version, and shared with the OS). See [ADR-0004](../decisions/0004-python-toolchain.md).
- **Explicit runtime deps** (`fastapi`, `uvicorn[standard]`, `pydantic-settings`) instead of
  `fastapi[standard]`, which also pulls in the CLI, Jinja2, etc. Production images should contain only what we use.
- **App factory + `--factory`**: no import-time side effects, and a fresh app per test ([fastapi.md](../concepts/fastapi.md#app-factory)).
- **Liveness never checks dependencies** ([health-checks.md](../concepts/health-checks.md)).
- **Local pre-commit hooks via `uv run --frozen`**: one version of ruff/mypy everywhere ([code-quality.md](../concepts/code-quality.md#pre-commit)).
- **Author email removed from `pyproject.toml`**: `uv init` copies it from git config, and the repo will be public.

## Concepts introduced
[uv](../concepts/uv.md) · [FastAPI](../concepts/fastapi.md) · [configuration](../concepts/configuration.md) ·
[health checks](../concepts/health-checks.md) · [code quality](../concepts/code-quality.md) · [testing](../concepts/testing.md)

## Commands we ran
```bash
# install uv without letting the installer edit ~/.bashrc (managed by another repo)
curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh
uv python install 3.14                                   # uv-managed Python 3.14.10
uv init --package --name brdata --python 3.14 --vcs none # src layout, git already initialized
uv add fastapi "uvicorn[standard]" pydantic-settings     # runtime deps
uv add --dev ruff mypy pytest pytest-asyncio pytest-cov httpx pre-commit   # dev group
uv run pre-commit autoupdate --repo https://github.com/pre-commit/pre-commit-hooks
uv run pre-commit install                                # write .git/hooks/pre-commit
make check                                               # ruff + mypy + pytest
uv run uvicorn brdata.main:create_app --factory --port 8765   # manual smoke test with curl
```

## What went wrong
- The editor showed *"Package `fastapi` is not installed in the selected environment"*: it was using
  the system interpreter. Fix: select `.venv/bin/python` (added to [troubleshooting](../troubleshooting.md)).
- Stopping the smoke-test server with `pkill -f "<pattern>"` also killed the shell running it,
  because that shell's own command line contained the pattern. Lesson: prefer killing by PID
  (`kill $!`), or Ctrl+C in an interactive terminal.

## Check your understanding
1. What's the difference between `fastapi>=0.162.0` in `pyproject.toml` and the entry for fastapi in `uv.lock`?
2. Why does `make install` use `uv sync --frozen`? What would happen without `--frozen` in CI?
3. Why must `/livez` never check the database?
4. What does `ASGITransport` change compared to starting uvicorn and calling `http://localhost:8000`?
5. `BRDATA_LOG_LEVEL=verbose make run` — what happens, and why is that good?
6. Why are ruff and mypy *local* pre-commit hooks instead of the official remote hooks?

## Exercises
- Add a setting `docs_enabled: bool = True` and make `create_app()` pass `docs_url=None` when it's
  false (a common production hardening). Write a test for both cases.
- Add an endpoint `GET /version` returning `{"version": __version__}` and test it.
- Break a type on purpose (return a `dict` from `livez`) and watch `make typecheck` catch it.
