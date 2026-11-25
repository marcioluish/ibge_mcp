---
title: FastAPI – the web framework
summary: FastAPI is an async web framework that uses type hints and Pydantic for validation and automatic OpenAPI docs. This repo builds the app with an app factory (`create_app`) and organizes endpoints in APIRouters per module.
tags: [fastapi, web, api, asgi]
related_code: [src/ibge_mcp/main.py, src/ibge_mcp/health/router.py]
status: living
last_verified: 2026-11-25
---

# FastAPI

## What it is
FastAPI is a Python web framework built on two libraries: **Starlette** (HTTP, routing, ASGI) and
**Pydantic** (validation and serialization). You declare endpoints as functions with type hints;
FastAPI reads those hints to validate input, serialize output, and generate the **OpenAPI** schema
(`/openapi.json`) plus the interactive docs (Swagger UI at `/docs`, ReDoc at `/redoc`).

It is an **ASGI** app: it doesn't listen on a port by itself. A server (**uvicorn**) does that and
calls the app for every request.

## Why we use it here
Async I/O, which matters because we'll call databases, MCP and an LLM concurrently. Pydantic everywhere
(the same models are used later by FastMCP and PydanticAI). And the generated OpenAPI is what FastMCP
will read to generate MCP tools in Phase 4.

## How we use it (patterns in this repo)

### App factory
`src/ibge_mcp/main.py` exposes `create_app()` instead of a module-level `app = FastAPI()`:
```python
def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, version=__version__)
    app.include_router(health_router)
    return app
```
uvicorn calls it with `--factory`: `uvicorn ibge_mcp.main:create_app --factory`. Why:
- **No side effects at import time.** Importing `ibge_mcp.main` doesn't build an app, read settings or
  (later) open DB pools.
- **Tests get a fresh app each time** (see `tests/conftest.py`), and can build it with different settings.
- **One composition root**: the only place that wires modules together (ADR-0002).

### Routers per module
Each module has an `APIRouter` (e.g. `src/ibge_mcp/health/router.py`) that the factory includes.
`tags=["health"]` groups the endpoints in `/docs`.

### Return type = response model
```python
@router.get("/livez")
async def livez() -> HealthStatus: ...
```
FastAPI uses the return annotation as the response model: it validates and serializes the output,
and documents it in OpenAPI. mypy also checks that we actually return a `HealthStatus`.

### `async def`
Endpoints are `async def`, so they run on the event loop. **Never** call blocking I/O
(`time.sleep`, `requests`, sync DB drivers) inside them: it freezes every request. Use async libraries, or
offload blocking work to a thread. ruff's `ASYNC` rules catch common cases.

## Gotchas
- `uvicorn ibge_mcp.main:create_app` *without* `--factory` fails: uvicorn would treat the function as the app.
- The Python package can't be named `fastapi`: it would shadow the library. That's why the package is `ibge_mcp`
  even though the folder is `fastapi/`.

## Learn more
- Tutorial: https://fastapi.tiangolo.com/tutorial/
- Bigger applications (routers): https://fastapi.tiangolo.com/tutorial/bigger-applications/
