"""Composition root: the one place that wires settings, modules and routers together.

Run with: ``uv run uvicorn ibge_mcp.main:create_app --factory --reload``
See learning/concepts/fastapi.md#app-factory.
"""

from fastapi import FastAPI

from ibge_mcp import __version__
from ibge_mcp.health.router import router as health_router
from ibge_mcp.settings import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, version=__version__)
    app.include_router(health_router)
    return app
