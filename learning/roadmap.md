---
title: Roadmap
summary: Phases and steps of the project with checkboxes; the single place that says where we are.
tags: [roadmap, plan]
status: living
last_verified: 2026-12-07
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
    subgraph hardening["Quality, cloud deploy and observability"]
        direction LR
        P6["P6 Evals"] --> P7["P7 AWS ECS deploy"] --> P8["P8 Observability"]
    end
    subgraph extensions["Extensions"]
        direction LR
        P9["P9 MongoDB"] --> P10["P10 gRPC + services"] --> P11["P11 Learning router"] --> P12["P12 Kubernetes"]
    end
    P5 --> P6
    P8 --> P9

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef wip fill:#fff3cd,stroke:#b8860b,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class P0 wip
    class P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12 planned
```

## Phase 0 – Foundation ⬅ you are here
- [x] 00-01 Repository and learning-docs skeleton
- [x] 00-02 Python project with uv: minimal FastAPI app, settings, tests, ruff, mypy, pre-commit
- [x] 00-03 Architecture diagrams (C4 levels, data pipeline, request flows, dev workflow) in Mermaid
- [x] 00-03b Rename the project from `brdata` to `ibge_mcp` (ADR-0006)
- [ ] 00-04 Docker: multi-stage image, Docker Compose, production uvicorn command
  ([deployment-and-scaling](concepts/deployment-and-scaling.md#uvicorn-defaults-and-why-theyre-not-production-settings))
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

## Phase 7 – Cloud deploy on AWS ECS (Fargate)
A real AWS deploy, created with Terraform at the start of a study session and destroyed at the end
([ADR-0007](decisions/0007-ecs-fargate-deploy-before-kubernetes.md),
[deployment-and-scaling](concepts/deployment-and-scaling.md)): VPC without NAT Gateway, ECR,
GitHub Actions → AWS via OIDC, ECS service on Fargate behind an ALB, small RDS Postgres with a slice of
the gold data, rolling deploys with automatic rollback, autoscaling plus a load test (how many users one
copy handles), teardown runbook.

## Phase 8 – Observability stack
Grafana LGTM (metrics, logs, traces) end to end: HTTP → agent → MCP → DB.

## Phase 9 – MongoDB
Conversation history, dataset catalog, pre-computed municipality profiles.

## Phase 10 – gRPC and splitting into services
Protobuf contracts (buf), internal gRPC, extract services from the modular monolith.

## Phase 11 – Learning router
Level 1: semantic router (embeddings + pgvector). Level 2: classifier trained on logged traces.

## Phase 12 – Kubernetes
kind/k3d locally, Helm or Kustomize, probes, HPA; compared with the ECS deploy from Phase 7.
Cloud deploy on EKS optional, one short session at most (EKS charges for the cluster itself; ADR-0007).
