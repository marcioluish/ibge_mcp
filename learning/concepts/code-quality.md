---
title: Code quality – ruff, mypy and pre-commit
summary: ruff lints and formats, mypy --strict checks types, and pre-commit runs them (plus hygiene checks) as git hooks before each commit, using the versions pinned in uv.lock.
tags: [ruff, mypy, pre-commit, linting, typing]
related_code: [pyproject.toml, .pre-commit-config.yaml, Makefile, .editorconfig]
status: living
last_verified: 2026-11-25
---

# Code quality

## ruff
A **linter** (finds bugs and bad patterns) and **formatter** (one consistent style) in one fast tool.
Config: `[tool.ruff]` in `pyproject.toml`. The rule families we enabled, and why:

| Code | Family | Example of what it catches |
|---|---|---|
| E, W, F | pycodestyle, pyflakes | unused imports, undefined names |
| I | isort | import order |
| N | pep8-naming | `myClass` instead of `MyClass` |
| UP | pyupgrade | old syntax (e.g. `Optional[X]` instead of `X \| None`) |
| B | bugbear | mutable default arguments, other likely bugs |
| C4, SIM, PTH | comprehensions, simplify, pathlib | needlessly complex code, `os.path` |
| RUF | ruff-specific | ambiguous unicode characters, etc. |
| S | bandit | security: hard-coded passwords, `eval`, insecure temp files |
| ASYNC | flake8-async | blocking calls (`time.sleep`, `open`) inside `async def` |
| PT | pytest style | pytest anti-patterns |
| FAST | FastAPI | FastAPI-specific mistakes |

`S101` (use of `assert`) is ignored only under `tests/`, because `assert` is how pytest works.

```bash
make lint     # check only (what CI does)
make format   # auto-fix + format
```

## mypy
A **static type checker**: it reads type hints and finds errors without running the code
(`str` passed where `int` was expected, a possibly-`None` value used as if it couldn't be, etc.).
- `strict = true` turns on every strict check, such as functions without annotations or implicit `Any`.
- The `pydantic.mypy` plugin teaches mypy how Pydantic models are built.
- Why strict from day one: adding types to existing untyped code is painful, and starting typed is cheap.
  When LLM output, DB rows and HTTP payloads cross module boundaries, types catch whole classes of bugs.

```bash
make typecheck
```

## pre-commit
A framework that installs **git hooks**: scripts git runs automatically before each commit. If a hook
fails (or modifies files), the commit stops so you can review.
Config: `.pre-commit-config.yaml`. Installed by `make install` (`pre-commit install`).

| Hook | Why |
|---|---|
| trailing-whitespace, end-of-file-fixer | clean diffs |
| check-yaml, check-toml, check-merge-conflict | broken config / forgotten conflict markers |
| check-added-large-files (1 MB) | stop an accidental dataset commit (data is GBs!) |
| detect-private-key | the repo is public |
| ruff-check, ruff-format, mypy (**local**) | same checks as `make check` |

**Why local hooks for ruff/mypy?** The usual remote hook (`ruff-pre-commit`) pins its own ruff
version, which can drift from the one in `uv.lock`, and then the editor, the hook and CI disagree.
Local hooks call `uv run --frozen ruff`, so all three use exactly the locked version.

```bash
uv run pre-commit run --all-files   # run every hook on the whole repo
uv run pre-commit autoupdate        # bump remote hook versions
```

## .editorconfig
Same whitespace rules in every editor (indentation, final newline, LF line endings).

## Learn more
- https://docs.astral.sh/ruff/rules/
- https://mypy.readthedocs.io/en/stable/
- https://pre-commit.com/
