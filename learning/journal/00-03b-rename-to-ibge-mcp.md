---
title: "00-03b – Rename the project from brdata to ibge_mcp"
summary: Renamed the package, uv project, env var prefix and docs from brdata to ibge_mcp before the first commit, and recorded the decision in ADR-0006.
tags: [naming, uv, refactor]
related_code: [pyproject.toml, uv.lock, src/ibge_mcp/, tests/, Makefile, .env.example, src/ibge_mcp/settings.py]
status: append-only
date: 2026-11-25
---

# 00-03b – Rename the project from brdata to ibge_mcp

## Goal
Give the project and its package the name it will have on GitHub (`ibge_mcp`), before the first
commit, so the public history never shows the working name. Step numbering: this is a small step between
00-03 and 00-04 (Docker), so it takes the suffix `b` to keep the PP-SS ids in order.

## What we built
- The package directory moved from `src/brdata/` to `src/ibge_mcp/` (`git mv`, so it stays staged).
- Every import, the Makefile `run` target, tests, `.env.example`, and the `BRDATA_*` env vars
  (now `IBGE_MCP_*`, see [settings.py](../../src/ibge_mcp/settings.py)).
- `pyproject.toml`: project name and coverage source.
- `uv.lock` regenerated so it records the new project name.
- Docs that describe the current code: README, AGENTS.md, glossary, roadmap, concept docs and diagrams.
- [ADR-0006](../decisions/0006-project-name-ibge-mcp.md) records the naming decision.
- The local folder was renamed from `fastapi/` to `ibge_mcp/` by hand (not a git operation), so the
  path, package and planned repository share one name.

Not changed on purpose: the journal entries and ADRs written before this step (they are append-only).
Where they say `brdata`, read `ibge_mcp`.

## Why this way
- **Rename now, not later:** the GitHub repository will be created with this name, and renaming a
  published package means breaking imports and env vars for anyone who installed it.
- **One name everywhere (`ibge_mcp`):** the package, the uv project and the repository share it. Python
  package names cannot contain hyphens, so underscores are used throughout.
- **Done with `sed` plus a check:** the replacement skipped `learning/journal/`, `learning/decisions/`
  and `uv.lock`, then `grep` confirmed nothing else still said `brdata`. The lock file was regenerated
  with `uv lock` rather than edited.

## Concepts introduced
None new. Relevant existing concepts: [uv](../concepts/uv.md), [configuration](../concepts/configuration.md).

## Commands we ran
```bash
git mv src/brdata src/ibge_mcp                                  # rename the package directory, keep it staged
grep -rIl "brdata" --exclude-dir=.git --exclude=uv.lock . \
  | grep -v -E '^\./learning/(journal|decisions)/' \
  | xargs sed -i 's/brdata/ibge_mcp/g'                          # rename in non-append-only files
grep -rIl "BRDATA_" --exclude-dir=.git --exclude=uv.lock . \
  | grep -v -E '^\./learning/(journal|decisions)/' \
  | xargs sed -i 's/BRDATA_/IBGE_MCP_/g'                        # rename the env var prefix
uv lock                                                         # regenerate uv.lock with the new project name
make check                                                      # lint + typecheck + tests
make run                                                        # smoke-test the API
grep -rIn -i "brdata" --exclude-dir=.git . | grep -v -E '^\./learning/(journal|decisions)/'   # leftovers: none
```

## What went wrong
None recorded for this step.

## Check your understanding
1. Why can't the Python package name contain a hyphen, and what would break if it did?
2. Why are older journal entries and ADRs left saying `brdata`, instead of being updated with the new name?
3. Why does `uv lock` need to run after the rename, and why not edit `uv.lock` with `sed` as well?

## Exercises
- Run `uv run python -c "import ibge_mcp; print(ibge_mcp.__version__)"` and explain why it works while
  `import IBGE-MCP` would not.
- Set `IBGE_MCP_LOG_LEVEL=DEBUG` and check that the old `BRDATA_LOG_LEVEL` is now ignored.
