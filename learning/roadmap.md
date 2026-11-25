---
title: Roadmap
summary: Phases and steps of the project with checkboxes; the single place that says where we are.
tags: [roadmap, plan]
status: living
last_verified: 2026-11-25
---

# Roadmap

Each step ends with something that runs, plus a journal entry. Step ids are `PP-SS` (phase-step)
and match journal file names.

## Progress at a glance

Legend: [architecture/README.md](architecture/README.md#legend-used-in-every-diagram). For *what* each
phase builds, see the [containers map](architecture/02-containers.md).

```mermaid
flowchart TB
    subgraph corepath["Core path: from raw data to an agent that answers"]
        direction LR
        P0["P0 Foundation<br/>3 of 5 steps"] --> P1["P1 Data discovery"] --> P2["P2 Ingestion + lake"] --> P3["P3 API + auth"] --> P4["P4 MCP server"] --> P5["P5 Agent + Bedrock"]
    end
    subgraph extensions["Hardening and extensions"]
        direction LR
        P6["P6 Evals"] --> P7["P7 Observability"] --> P8["P8 MongoDB"] --> P9["P9 gRPC + services"] --> P10["P10 Learning router"] --> P11["P11 Kubernetes"]
    end
    P5 --> P6

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef wip fill:#fff3cd,stroke:#b8860b,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class P0 wip
    class P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11 planned
```

## Phase 0 – Foundation ⬅ you are here
- [x] 00-01 Repository and learning-docs skeleton
- [x] 00-02 Python project with uv: minimal FastAPI app, settings, tests, ruff, mypy, pre-commit
- [x] 00-03 Architecture diagrams (C4 levels, data pipeline, request flows, dev workflow) in Mermaid
- [x] 00-03b Rename the project from `brdata` to `ibge_mcp` (ADR-0006)
- [ ] 00-04 Docker: multi-stage image, Docker Compose
- [ ] 00-05 GitHub repository (public) and CI with GitHub Actions (including rendering the Mermaid diagrams)

## Phase 1 – Data discovery
Download samples of each source (IBGE, INEP, RAIS, ...), profile them with DuckDB (schemas, sizes,
keys, nulls), write `data-sources/` cards, then **brainstorm questions → endpoints/tools together**.

## Phase 2 – Ingestion and data lake
Python scripts → MinIO (S3-compatible) lake in bronze/silver/gold layers (Parquet) → Postgres
(serving layer, star schema, Alembic migrations).

## Phase 3 – API
Feature modules (hexagonal), OAuth2/JWT, error format (RFC 9457), pagination, OpenTelemetry from here on.

## Phase 4 – MCP server
FastMCP: tools generated from the API, then curated intent-level tools; tested with MCP Inspector and Cursor.

## Phase 5 – Agent
AWS account (runbook), Terraform (IAM + budget alert), PydanticAI + Claude Haiku on Bedrock,
CLI and `ask_analyst` MCP tool, structured output, usage limits, Phoenix for LLM traces.

## Phase 6 – Evals and LLM quality
pydantic-evals datasets, LLM-as-judge, tool-selection accuracy.

## Phase 7 – Observability stack
Grafana LGTM (metrics, logs, traces) end to end: HTTP → agent → MCP → DB.

## Phase 8 – MongoDB
Conversation history, dataset catalog, pre-computed municipality profiles.

## Phase 9 – gRPC and splitting into services
Protobuf contracts (buf), internal gRPC, extract services from the modular monolith.

## Phase 10 – Learning router
Level 1: semantic router (embeddings + pgvector). Level 2: classifier trained on logged traces.

## Phase 11 – Kubernetes
kind/k3d locally, Helm or Kustomize, probes, HPA. Optional cloud deploy.
