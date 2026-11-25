---
title: Glossary
summary: One-line definitions of every term used in the project, with links to the concept docs.
tags: [glossary, reference]
status: living
last_verified: 2026-11-25
---

# Glossary

| Term | Definition |
|---|---|
| ADR | *Architecture Decision Record*: a short doc recording one decision, its context, alternatives and consequences. See [decisions/](decisions/). |
| AGENTS.md | Cross-tool convention: a root file that AI coding assistants read first for project context. |
| App factory | A function (`create_app()`) that builds and returns the app instead of creating it at import time. See [concepts/fastapi.md](concepts/fastapi.md#app-factory). |
| ASGI | *Asynchronous Server Gateway Interface*: the contract between async Python web apps (FastAPI) and servers (uvicorn). |
| C4 model | A way to draw software architecture at four zoom levels: system context, containers, components, code. See [architecture/](architecture/README.md). |
| Composition root | The single place where an app's pieces are wired together (`src/ibge_mcp/main.py`). |
| Container (C4) | Anything that runs or stores data (an app, a database, a job). Not necessarily a Docker container. |
| Coverage | Percentage of code lines/branches executed by the tests. |
| Dependency group | A named set of dependencies that isn't part of the package (e.g. `dev`). Defined by PEP 735. |
| Fail fast | Detect invalid configuration at startup instead of at the first request that needs it. |
| FastAPI | Async Python web framework built on Starlette (HTTP) and Pydantic (validation). See [concepts/fastapi.md](concepts/fastapi.md). |
| Hexagonal architecture | *Ports and adapters*: business logic in the center, I/O (HTTP, DB, MCP) in replaceable adapters around it. See [ADR-0002](decisions/0002-modular-monolith-with-hexagonal-modules.md). |
| ibge_mcp | The project's name, Python package (`src/ibge_mcp/`) and planned repository. Replaced the working name `brdata`. See [ADR-0006](decisions/0006-project-name-ibge-mcp.md). |
| Liveness probe | "Is the process alive?" If it fails, the orchestrator restarts the container. See [concepts/health-checks.md](concepts/health-checks.md). |
| Lockfile | A file (`uv.lock`) pinning the exact version of every direct and transitive dependency, for reproducible installs. |
| MCP | *Model Context Protocol*: a standard way to expose tools/data to LLM clients (JSON-RPC based). |
| Medallion architecture | Data lake layers: **bronze** (raw), **silver** (clean, typed), **gold** (aggregated, query-ready). See [architecture/04-data-pipeline.md](architecture/04-data-pipeline.md). |
| Mermaid | Text syntax for diagrams inside markdown; rendered by GitHub and by editor extensions. See [ADR-0005](decisions/0005-diagrams-as-code-with-mermaid.md). |
| Modular monolith | One deployable app whose code is split into modules with strict boundaries, so they can become services later. |
| mypy | Static type checker for Python. See [concepts/code-quality.md](concepts/code-quality.md#mypy). |
| OpenAPI | Machine-readable description of an HTTP API; FastAPI generates it at `/openapi.json`. |
| Port / adapter | Hexagonal architecture: a *port* is an interface the core declares (e.g. a repository); an *adapter* implements it with real I/O (Postgres) or exposes the core (HTTP, MCP). |
| pre-commit | Framework that runs checks as git hooks before each commit. See [concepts/code-quality.md](concepts/code-quality.md#pre-commit). |
| Pydantic | Data validation library using type hints; the backbone of FastAPI. |
| pydantic-settings | Pydantic extension that loads settings from env vars and `.env` files. See [concepts/configuration.md](concepts/configuration.md). |
| Readiness probe | "Can it serve traffic now?" If it fails, traffic stops being routed to it, but it isn't restarted. |
| ruff | Fast Python linter + formatter (Rust). See [concepts/code-quality.md](concepts/code-quality.md#ruff). |
| Sequence diagram | A diagram of messages between participants, ordered in time from top to bottom. See [architecture/05-request-flows.md](architecture/05-request-flows.md). |
| src layout | Code in `src/<package>/`, so tests run against the *installed* package, not loose files. |
| Twelve-factor app | Methodology for cloud apps; factor III: store config in the environment. |
| uv | Fast Python package and project manager (Rust): Python versions, venvs, dependencies, lockfile. See [concepts/uv.md](concepts/uv.md). |
| uvicorn | ASGI server that runs the FastAPI app. |
| Virtual environment (`.venv`) | Isolated folder with a Python interpreter and the project's packages. |
