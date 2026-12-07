---
title: "ADR-0001 – Project scope and constraints"
summary: Brazilian municipal public data, local-first infrastructure (AWS only for Bedrock/S3), Claude Haiku via config, open-source observability, OAuth2/JWT, and the CLI/MCP interfaces.
tags: [adr, scope]
status: append-only
adr_status: accepted (decision 2 amended by ADR-0007)
date: 2026-11-04
---

# ADR-0001 – Project scope and constraints

## Context
This is a learning project: the owner wants hands-on experience with FastAPI, FastMCP, PydanticAI,
AWS Bedrock, SQL/NoSQL/data lakes, observability, gRPC, Terraform, Docker and Kubernetes, all built
with production-grade practices. Money and machine resources are limited, and the owner wants to
spend as few Claude Code credits as possible on Q&A.

## Options considered
- **Data:** worldwide by country (World Bank, OWID: small, easy) vs **Brazil by municipality**
  (IBGE, INEP, RAIS, DATASUS: GBs, messy formats, 5,570 municipalities sharing one join key).
- **Hosting:** full AWS deploy (ECS/EKS, RDS: realistic but costs money every month) vs
  **local-first** (Docker on the dev machine, AWS only where there's no local equivalent).
- **User interface:** Claude Code/Desktop as the MCP client (but then Claude, not our agent, does
  the reasoning, and it uses Claude credits) vs **a CLI + MCP Inspector + Cursor**, with our agent
  also exposed as an MCP tool.

## Decision
1. **Data:** Brazil, municipality level. Endpoints are *not* designed up front: Phase 1 downloads
   and profiles the data first, then we brainstorm questions → endpoints.
2. **Infrastructure:** everything runs locally in Docker (Kubernetes later). AWS is used only for
   **Bedrock** (LLM) and **S3** (optional). The AWS account will be created in Phase 5, with
   a budget alert in place before anything else.
3. **LLM:** Claude **Haiku 5.5** on Bedrock to start; the model id lives in configuration so it can
   change without code changes.
4. **Interfaces:** REST API; MCP server for any MCP client (MCP Inspector for testing, Cursor);
   our PydanticAI agent reachable from a **CLI** and from an **`ask_analyst` MCP tool**.
5. **Observability:** open-source and self-hosted only (OpenTelemetry, Grafana LGTM, Phoenix).
6. **Auth:** OAuth2 / JWT.
7. **Repository:** public on GitHub. Therefore no secret is ever committed (pre-commit
   `detect-private-key`, `.env` git-ignored, GitHub secret scanning).
8. **Docs:** English; everything that's learned is stored in `learning/` (see ADR-0003).

## Consequences
- Real "big data" problems (GB-sized files, odd encodings, layouts that change across years) are part of the learning.
- Local resource limits matter (WSL RAM/disk); runbooks will cover them.
- Running costs stay close to zero until Phase 5; after that they depend on Bedrock usage.
