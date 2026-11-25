# AGENTS.md

Entry point for AI assistants (Cursor, Claude Code, others) working in this repository.
Humans: start at [README.md](README.md) and [learning/README.md](learning/README.md).

## What this project is

A **learning project held to production-grade practices**. It builds a Python backend over
massive Brazilian public data (by municipality: IBGE, INEP, RAIS, ...) and exposes it as:

- a REST API (FastAPI);
- MCP tools (FastMCP) for MCP clients such as MCP Inspector and Cursor;
- an LLM agent (PydanticAI + Claude Haiku on AWS Bedrock), reachable from a CLI and from an
  `ask_analyst` MCP tool.

The owner is learning every tool in the stack. **Explaining *why* matters as much as working code.**
Scope and constraints: [ADR-0001](learning/decisions/0001-project-scope-and-constraints.md).

## Current state

- Phase **0 – Foundation**. Live checklist: [learning/roadmap.md](learning/roadmap.md).
- Latest step: the highest-numbered file in [learning/journal/](learning/journal/).
- Big picture and progress: [learning/architecture/02-containers.md](learning/architecture/02-containers.md).
- **Next step: 00-04 – Docker** (multi-stage image, Docker Compose).
- **Open decisions for the owner** (ask before the first commit/push):
  1. make the first commit (00-01 to 00-03b are staged or new, not committed);
  2. create the GitHub repository `ibge_mcp` and push (public, so it needs the owner's OK).
- **Settled:** project name `ibge_mcp` ([ADR-0006](learning/decisions/0006-project-name-ibge-mcp.md));
  git uses the GitHub no-reply email in the repo config; license MIT (`LICENSE`).
- Session workflow (one session per step, model choice): [learning/runbooks/working-with-ai-assistants.md](learning/runbooks/working-with-ai-assistants.md).

## Repository map

| Path | What lives there |
|---|---|
| `src/ibge_mcp/main.py` | Composition root: `create_app()` builds the FastAPI app |
| `src/ibge_mcp/settings.py` | Typed settings from env vars (`IBGE_MCP_*`) or `.env` |
| `src/ibge_mcp/health/` | `/livez` and `/readyz` probes |
| `tests/unit/` | Fast tests, no I/O |
| `tests/api/` | In-process HTTP tests against the ASGI app (no server, no network) |
| `learning/` | Knowledge base: concepts, decisions (ADRs), journal, runbooks, Q&A |
| `learning/architecture/` | Mermaid diagrams (C4 levels, data, request flows), colored by build status |
| `pyproject.toml` | Dependencies and all tool configuration (ruff, mypy, pytest, coverage) |
| `uv.lock` | Exact pinned versions of every dependency: the source of truth for library APIs |

## Commands

```bash
make install   # uv sync --frozen + git hooks
make run       # API on http://127.0.0.1:8000 (Swagger UI at /docs)
make check     # lint + typecheck + tests (what CI runs)
make format    # auto-fix lint + format
```

## Architecture rules

- **Modular monolith** with **hexagonal** feature modules ([ADR-0002](learning/decisions/0002-modular-monolith-with-hexagonal-modules.md)):
  `domain` (pure Python) → `application` (use cases, ports) → `adapters` (http, mcp, grpc, db).
  Domain and application code never import FastAPI, FastMCP, gRPC or database drivers.
- Configuration only through `ibge_mcp.settings.get_settings()`. **No secrets in code, ever** (public repo).
- Async I/O end to end; every external call has a timeout.
- Pydantic models at every boundary (HTTP, MCP, LLM output).

## Code conventions

Python 3.14 · uv · ruff · mypy `--strict` · pytest. Type hints everywhere.
Comments explain *why* and point to docs: `# see learning/concepts/<file>.md#<section>`.

## Documentation rules (definition of done)

Every change that alters behaviour or introduces a tool must, **in the same commit**:

1. add a journal entry `learning/journal/PP-SS-slug.md` (template: `learning/_templates/journal.md`);
2. create or update the concept doc of each tool introduced (`learning/concepts/`);
3. add an ADR for any decision that had real alternatives (`learning/decisions/`);
4. update `learning/roadmap.md`, `learning/glossary.md`, and this file's map/state if they changed;
   update the diagrams in `learning/architecture/` (and the roadmap progress diagram) when a block
   or arrow is added, or changes status (ADR-0005);
5. refresh `last_verified` in the frontmatter of every living doc touched.

Journal entries and ADRs are **append-only**: never rewrite them; supersede with a new one.

## Answering questions (Q&A mode)

- Answer from `learning/` and the code first, and cite file paths.
- If the docs don't cover it, say so, answer from general knowledge (marked as such), and suggest
  which file/section should receive the explanation.
- Library APIs (FastMCP, PydanticAI, Bedrock, ...) change fast: trust the versions in `uv.lock` and
  the patterns in `learning/concepts/` over memory, and flag uncertainty.
