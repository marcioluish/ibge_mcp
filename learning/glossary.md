---
title: Glossary
summary: One-line definitions of every term used in the project, with links to the concept docs.
tags: [glossary, reference]
status: living
last_verified: 2026-12-07
---

# Glossary

| Term | Definition |
|---|---|
| ADR | *Architecture Decision Record*: a short doc recording one decision, its context, alternatives and consequences. See [decisions/](decisions/). |
| AGENTS.md | Cross-tool convention: a root file that AI coding assistants read first for project context. |
| ALB | *Application Load Balancer*: AWS's HTTP load balancer; receives every request and forwards it to a healthy copy of the app (Phase 7). See [concepts/deployment-and-scaling.md](concepts/deployment-and-scaling.md). |
| App factory | A function (`create_app()`) that builds and returns the app instead of creating it at import time. See [concepts/fastapi.md](concepts/fastapi.md#app-factory). |
| ASGI | *Asynchronous Server Gateway Interface*: the contract between async Python web apps (FastAPI) and servers (uvicorn). |
| Autoscaling | Adding or removing copies of the app automatically, based on a metric such as CPU or requests per copy. |
| C4 model | A way to draw software architecture at four zoom levels: system context, containers, components, code. See [architecture/](architecture/README.md). |
| Composition root | The single place where an app's pieces are wired together (`src/ibge_mcp/main.py`). |
| Container (C4) | Anything that runs or stores data (an app, a database, a job). Not necessarily a Docker container. |
| Coverage | Percentage of code lines/branches executed by the tests. |
| Dependency group | A named set of dependencies that isn't part of the package (e.g. `dev`). Defined by PEP 735. |
| ECS | *Elastic Container Service*: AWS's own platform for running containers; a running copy is a *task*, and a *service* keeps N tasks running (Phase 7). See [concepts/deployment-and-scaling.md](concepts/deployment-and-scaling.md). |
| EKS | *Elastic Kubernetes Service*: AWS's managed Kubernetes; charges for the cluster itself on top of the machines. |
| Fail fast | Detect invalid configuration at startup instead of at the first request that needs it. |
| Fargate | ECS mode where AWS provides the machines: you ask for CPU and memory per task and never manage servers. |
| FastAPI | Async Python web framework built on Starlette (HTTP) and Pydantic (validation). See [concepts/fastapi.md](concepts/fastapi.md). |
| Hexagonal architecture | *Ports and adapters*: business logic in the center, I/O (HTTP, DB, MCP) in replaceable adapters around it. See [ADR-0002](decisions/0002-modular-monolith-with-hexagonal-modules.md). |
| Horizontal scaling | Adding capacity by running more copies of the app (behind a load balancer) instead of a bigger machine. |
| ibge_mcp | The project's name, Python package (`src/ibge_mcp/`) and planned repository. Replaced the working name `brdata`. See [ADR-0006](decisions/0006-project-name-ibge-mcp.md). |
| Keep-alive (HTTP) | Reusing one open connection for several requests. uvicorn's keep-alive timeout must be longer than the load balancer's idle timeout, or users get random 502s. |
| Kubernetes | Open-source platform that runs containers on any cloud or machine (pods, deployments, HPA). Local in Phase 12. See [concepts/deployment-and-scaling.md](concepts/deployment-and-scaling.md). |
| Little's law | Requests in flight = requests per second × seconds per request; used to size concurrency limits. |
| Liveness probe | "Is the process alive?" If it fails, the orchestrator restarts the container. See [concepts/health-checks.md](concepts/health-checks.md). |
| Load balancer | The single entry point that spreads requests across healthy copies of the app and stops sending traffic to unhealthy ones. |
| Load shedding | Rejecting extra requests quickly (e.g. 503 from uvicorn's `--limit-concurrency`) so the ones accepted stay fast. |
| Lockfile | A file (`uv.lock`) pinning the exact version of every direct and transitive dependency, for reproducible installs. |
| Make | Task menu: `make install`, `make check`, and the other short commands in the `Makefile`. See [concepts/make.md](concepts/make.md). |
| MCP | *Model Context Protocol*: a standard way to expose tools/data to LLM clients (JSON-RPC based). |
| Medallion architecture | Data lake layers: **bronze** (raw), **silver** (clean, typed), **gold** (aggregated, query-ready). See [architecture/04-data-pipeline.md](architecture/04-data-pipeline.md). |
| Mermaid | Text syntax for diagrams inside markdown; rendered by GitHub and by editor extensions. See [ADR-0005](decisions/0005-diagrams-as-code-with-mermaid.md). |
| Modular monolith | One deployable app whose code is split into modules with strict boundaries, so they can become services later. |
| mypy | Static type checker for Python. See [concepts/code-quality.md](concepts/code-quality.md#mypy). |
| OpenAPI | Machine-readable description of an HTTP API; FastAPI generates it at `/openapi.json`. |
| Port / adapter | Hexagonal architecture: a *port* is an interface the core declares (e.g. a repository); an *adapter* implements it with real I/O (Postgres) or exposes the core (HTTP, MCP). |
| pre-commit | Framework that runs checks as git hooks before each commit. See [concepts/code-quality.md](concepts/code-quality.md#pre-commit). |
| Phony target (`.PHONY`) | A Make target that is a command, not a file, so Make runs it every time. See [concepts/make.md](concepts/make.md#phony-targets). |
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
