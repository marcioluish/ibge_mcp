"""Liveness and readiness endpoints. See learning/concepts/health-checks.md."""

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthStatus(BaseModel):
    status: Literal["ok"]


@router.get("/livez")
async def livez() -> HealthStatus:
    """Is the process alive? Must NOT check dependencies (a DB outage must not restart us)."""
    return HealthStatus(status="ok")


@router.get("/readyz")
async def readyz() -> HealthStatus:
    """Can we serve traffic? Dependency checks (Postgres, MongoDB...) get added as they arrive."""
    return HealthStatus(status="ok")
