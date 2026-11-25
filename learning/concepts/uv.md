---
title: uv – Python, venvs, dependencies and lockfile in one tool
summary: uv installs Python versions, creates .venv, resolves/locks dependencies in uv.lock and runs commands with `uv run`. This repo uses uv 0.13.x with Python 3.14.
tags: [uv, tooling, dependencies, python]
related_code: [pyproject.toml, uv.lock, .python-version, Makefile]
status: living
last_verified: 2026-11-25
---

# uv

## What it is
uv (by Astral, written in Rust) replaces several classic tools at once: `pyenv` (installing Python
versions), `venv` (virtual environments), `pip`/`pip-tools` (installing and locking packages) and
`pipx` (CLI tools). It is much faster than pip because of parallel downloads, a global cache and hard links.

## Why we use it here
Reproducibility: the laptop, CI and the Docker image must have *exactly* the same versions.
uv makes that a single command (`uv sync --frozen`). See [ADR-0004](../decisions/0004-python-toolchain.md).

## How we use it (patterns in this repo)

### The three files
| File | Who edits it | Purpose |
|---|---|---|
| `pyproject.toml` | you (or `uv add`) | *Intent*: direct dependencies with **lower bounds** (`fastapi>=0.162.0`) |
| `uv.lock` | only uv | *Reality*: exact versions + hashes of **every** package, including transitive ones |
| `.python-version` | you | Python version for this project (`3.14`) |

Both `pyproject.toml` and `uv.lock` are committed. You never edit `uv.lock` by hand.

### Everyday commands
```bash
uv sync                 # make .venv match uv.lock (installs/removes packages)
uv sync --frozen        # same, but fail instead of updating the lock (CI, Docker, `make install`)
uv add httpx            # add a runtime dependency (updates pyproject + lock + .venv)
uv add --dev pytest     # add to the `dev` dependency group (PEP 735), not shipped to production
uv remove httpx         # remove a dependency
uv lock --upgrade       # upgrade every package to the newest version allowed by pyproject
uv lock --upgrade-package fastapi   # upgrade just one
uv run pytest           # run a command inside .venv (no need to "activate" it)
uv tree --depth 1       # show the dependency tree
uv python install 3.14  # install a Python version managed by uv (in ~/.local/share/uv/python)
```

### `uv run` vs activating the venv
`uv run <cmd>` checks that `.venv` is in sync with the lock, then runs the command with `.venv` on
the PATH. Activating (`source .venv/bin/activate`) also works, but `uv run` is explicit and can't go stale.

### Why there's a build backend (`uv_build`)
With the src layout, `ibge_mcp` is installed into `.venv` as an editable package, so `import ibge_mcp`
works the same way in tests, uvicorn and Docker. `uv_build` is the backend that builds that package.

## Gotchas
- uv was installed with `UV_NO_MODIFY_PATH=1` so it wouldn't edit `~/.bashrc` (managed by another
  repo); it lives in `~/.local/bin`, which is already on the PATH.
- The system Python (`/usr/bin/python3`, 3.14.4) is **not** used; uv installed 3.14.10 for the project.
- If the editor complains that packages are "not installed", select `.venv/bin/python` as the interpreter
  (see [troubleshooting](../troubleshooting.md)).

## Learn more
- https://docs.astral.sh/uv/ (Concepts → Projects is the best page to start with)
- PEP 735 (dependency groups): https://peps.python.org/pep-0735/
