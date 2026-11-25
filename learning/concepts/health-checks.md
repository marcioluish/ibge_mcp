---
title: Health checks – liveness vs readiness
summary: /livez answers "is the process alive?" (never checks dependencies); /readyz answers "can it serve traffic?" (will check Postgres, MongoDB, etc.). Docker and Kubernetes use them to restart containers and route traffic.
tags: [health, observability, kubernetes, docker]
related_code: [src/ibge_mcp/health/router.py, tests/api/test_health.py]
status: living
last_verified: 2026-11-25
---

# Health checks

## What it is
Orchestrators (Docker Compose, Kubernetes, load balancers) poll HTTP endpoints to decide what to do
with a container:

| Probe | Question | On failure | Checks dependencies? |
|---|---|---|---|
| **Liveness** `/livez` | Is the process alive and not deadlocked? | **Restart** the container | **No** |
| **Readiness** `/readyz` | Can it serve requests right now? | **Stop sending traffic** (no restart) | **Yes** (DB, etc.) |

## Why the distinction matters
If liveness checked Postgres and Postgres went down, the orchestrator would restart *every* API
container in a loop, which fixes nothing and adds a restart storm on top of the outage. Readiness
failing just takes the instance out of rotation until the dependency recovers.

## How we use it (patterns in this repo)
- Both endpoints return `{"status": "ok"}` today; `/readyz` will gain dependency checks (with short
  timeouts) when Postgres arrives in Phase 2.
- The `z` suffix (`livez`, `readyz`) is a Kubernetes convention; it also avoids colliding with a
  business route called `/health`.
- Tested in `tests/api/test_health.py`, including that they appear in the OpenAPI schema.

## Gotchas
- Probes must be cheap and fast; they run every few seconds.
- Never put authentication on probes (the orchestrator has no token).

## Learn more
- https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
