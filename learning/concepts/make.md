---
title: Make – short names for the project's commands
summary: GNU Make reads the Makefile and turns short names (make install, make check) into the real uv commands. It is the task menu; uv is the package manager.
tags: [make, tooling, workflow]
related_code: [Makefile]
status: living
last_verified: 2026-12-07
---

# Make

## What it is
GNU Make reads a `Makefile`. You type `make test`; Make finds the `test` target and runs the shell
lines under it. Those lines are the **recipe**.

Make is old and was built to compile files: "rebuild `app.o` only when `app.c` changed." This
project does not compile anything. Here Make is only a menu of commands, the same job as the
`scripts` section in a Node `package.json` (`npm test`, `npm run lint`). Installing packages is a
different job, and that job belongs to [uv](uv.md): `uv sync` is the counterpart of `npm install`.
Every recipe starts with `uv run` so the command uses `.venv` and the versions in `uv.lock`.

Make is not pinned. Whatever GNU Make is on the machine is fine (this environment has 4.4.1). The
commands themselves are pinned, because they go through uv.

## Why we use it here
The real commands are long (`uv run uvicorn ibge_mcp.main:create_app --factory --reload`). A short
name is easier to remember, and `make help` prints the list from the `Makefile`, so the menu cannot
drift away from the commands. [ADR-0004](../decisions/0004-python-toolchain.md) chose a `Makefile`
for that.

Python has no standard "dev scripts" table. `[project.scripts]` in `pyproject.toml` is for
installable commands, a different idea from `npm run`. A separate task runner (`just`, `poe`) would
be another tool to install. Make is already on Linux and macOS.

`make check` is the bundle that lint, typecheck, and tests share. The same three checks run in the
terminal, in pre-commit, and (from step 00-05) in CI. See
[the dev-workflow diagram](../architecture/06-dev-workflow.md).

## How we use it (patterns in this repo)

`make` with no name runs `help`, because of `.DEFAULT_GOAL := help`. `help` prints every target
that has a `##` comment.

| Command | Recipe |
|---|---|
| `make install` | `uv sync --frozen`, then `uv run pre-commit install` |
| `make run` | API on http://127.0.0.1:8000 with auto-reload (development only) |
| `make lint` / `make format` | ruff, check only or auto-fix |
| `make typecheck` | `uv run mypy` |
| `make test` | `uv run pytest --cov` |
| `make check` | `lint`, then `typecheck`, then `test` |

`check: lint typecheck test` means Make runs those three first, in that order, and stops at the
first failure. Details of each tool: [code quality](code-quality.md), [testing](testing.md).

### Phony targets
Make assumes a target name is a file it should create. If a file with that name already exists,
Make says it is up to date and skips the recipe. `make test` would then do nothing whenever a file
named `test` happened to exist, and it would still exit 0.

`.PHONY: help install run lint format typecheck test check` means "these names are commands, not
files. Run them every time."

## Gotchas
- Recipe lines must start with a **tab**, not spaces. Spaces produce `missing separator`.
- A new command needs three things in the `Makefile`: the target, a `##` comment (so `make help`
  lists it), and its name on the `.PHONY` line.
- Make does not know about `.venv`. A recipe that calls `pytest` or `ruff` directly can hit the
  wrong Python. Call them through `uv run`.

## Learn more
- GNU Make manual: https://www.gnu.org/software/make/manual/make.html
- The decision to add a Makefile: [ADR-0004](../decisions/0004-python-toolchain.md)
