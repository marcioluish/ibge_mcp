---
title: "ADR-0004 – Python toolchain: uv, Python 3.14, ruff, mypy strict, pytest, pre-commit"
summary: uv manages Python, venv, dependencies and lockfile; ruff lints and formats; mypy --strict type-checks; pytest tests; pre-commit runs the checks before each commit using the versions pinned in uv.lock.
tags: [adr, tooling, python]
related_code: [pyproject.toml, uv.lock, .python-version, .pre-commit-config.yaml, Makefile]
status: append-only
adr_status: accepted
date: 2026-11-04
---

# ADR-0004 – Python toolchain

## Context
We need reproducible installs (the same versions on the laptop, in CI and in Docker), fast feedback,
and guardrails that catch mistakes before they reach a commit, preferably with as few tools as possible.

## Options considered
- **Package/project manager:** pip + venv + pip-tools / Poetry / **uv**.
- **Python version:** 3.15 (released about a month ago; some libraries may lack wheels) / **3.14** (one year of ecosystem support).
- **Lint/format:** flake8 + isort + black (three tools) / **ruff** (one tool, much faster).
- **Type checking:** pyright / **mypy** (most mature; Pydantic ships a mypy plugin).
- **Hook versions:** remote pre-commit mirrors (versions can drift from `uv.lock`) / **local hooks via `uv run`**.

## Decision
- **uv** for everything: installs Python itself (`.python-version` = 3.14, managed by uv, independent
  of the system Python), creates `.venv`, resolves and locks dependencies (`uv.lock`), runs commands (`uv run`).
- **src layout** (`src/brdata/`) with the `uv_build` backend.
- **ruff** for lint and format, **mypy `--strict`** with the Pydantic plugin, **pytest** with
  pytest-asyncio (auto mode), pytest-cov, and httpx for in-process API tests.
- **pre-commit**: generic hygiene hooks from `pre-commit-hooks`; ruff and mypy as *local* hooks through
  `uv run --frozen`, so the hook, the editor and CI use exactly the same versions.
- A **Makefile** gives short, discoverable commands (`make help`).
- All tool configuration lives in `pyproject.toml`.

## Consequences
- One command (`make install`) reproduces the whole environment from `uv.lock`.
- Strict typing slows the very first lines down a little, and pays off once the code involves async, DB and LLM boundaries.
- Upgrading Python later (e.g. to 3.15) is a one-line change in `.python-version` + `requires-python`, then `uv sync`.
