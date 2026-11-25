---
title: "ADR-0006 – Project name: ibge_mcp (package and repository)"
summary: The project and its Python package are named ibge_mcp, replacing the working name brdata, so the name says what the project does and matches the GitHub repository.
tags: [adr, naming]
status: append-only
adr_status: accepted
date: 2026-11-25
---

# ADR-0006 – Project name: ibge_mcp

## Context
The project was created as `brdata` (see [ADR-0002](0002-modular-monolith-with-hexagonal-modules.md) and
[ADR-0004](0004-python-toolchain.md)). `brdata` is generic: it says "Brazilian data" but not what the
project does. The project is a public repository that exposes IBGE-derived data through a REST API,
MCP tools and an LLM agent, so the name should be easy to find and say what it is. The name must also be
the same in the Python package, the uv project and the GitHub repository, to avoid confusion.

## Options considered
1. **Keep `brdata`.** No work now, but the name stays generic and says nothing about the MCP side.
2. **`ibge_mcp`.** Says what the project serves (IBGE data) and that it is an MCP server. Valid Python
   package name (lowercase, underscore).
3. **`IBGE-MCP` (hyphenated).** Reads well, but hyphens are not allowed in Python package names, so the
   import name would have to differ from the project name. Rejected: one name everywhere is simpler.

## Decision
Option 2. The Python package is `src/ibge_mcp/`, the uv project is `ibge_mcp`, and the GitHub repository
will be `ibge_mcp`. The environment variable prefix changes from `BRDATA_*` to `IBGE_MCP_*`, so every
setting name follows the package name.

## Consequences
- Imports, entry points and env vars use `ibge_mcp` / `IBGE_MCP_`. Older journal entries and ADRs still
  say `brdata` and `BRDATA_`; they are history and are not edited (append-only rule in
  [AGENTS.md](../../AGENTS.md)). When reading them, `brdata` means `ibge_mcp`.
- Renaming a published package later would be more costly than now, which is why the rename happens
  before the first commit.
- The local folder was renamed from `fastapi/` to `ibge_mcp/` to match, so the path, package and
  repository share one name. Git history is unaffected by the folder name.
