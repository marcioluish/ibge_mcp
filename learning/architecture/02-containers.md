---
title: "C4 level 2 – Containers (the big-picture map)"
summary: Every runtime block of the target architecture (REST API, MCP server, agent, ingestion jobs, PostgreSQL, MongoDB, MinIO data lake, Grafana LGTM, Phoenix, Bedrock), how they communicate, and the phase in which each one gets built.
tags: [architecture, diagrams, c4, containers, progress]
status: living
last_verified: 2026-12-07
---

# C4 level 2 – Containers

In C4, a *container* is anything that runs or stores data: an app, a database, a job. It is not
necessarily a Docker container, although here most of them will be. This is **the map of the whole
project**; colors show what exists today (legend: [README](README.md#legend-used-in-every-diagram)).

```mermaid
flowchart TB
    subgraph clients["Clients"]
        browser["Browser / curl<br/>Swagger UI"]
        cli["CLI<br/>typer · P5"]
        mcpclients["MCP Inspector, Cursor<br/>P4"]
    end

    subgraph app["ibge_mcp app: modular monolith, split into services in P10"]
        api["REST API<br/>FastAPI · P0 / P3"]
        mcp["MCP server<br/>FastMCP · P4"]
        agent["Agent<br/>PydanticAI · P5"]
        ingest["Ingestion jobs<br/>Python scripts · P2"]
    end

    subgraph storage["Storage"]
        pg[("PostgreSQL<br/>serving layer · P2")]
        lake[("Data lake<br/>MinIO + Parquet · P2")]
        mongo[("MongoDB<br/>conversations, catalog · P9")]
    end

    subgraph obs["Observability: open source"]
        lgtm["Grafana LGTM<br/>metrics, logs, traces · P8"]
        phoenix["Phoenix<br/>LLM traces · P5"]
    end

    bedrock["AWS Bedrock<br/>Claude Haiku · P5"]
    sources["Public data sources<br/>IBGE, INEP, RAIS"]

    browser -->|"HTTP"| api
    cli -->|"run question"| agent
    mcpclients -->|"MCP"| mcp
    mcp -->|"ask_analyst tool"| agent
    agent -->|"calls data tools"| mcp
    agent -->|"LLM calls"| bedrock
    mcp -->|"HTTP, gRPC in P10"| api
    api -->|"SQL"| pg
    api -->|"DuckDB queries"| lake
    agent -->|"history"| mongo
    ingest -->|"download"| sources
    ingest -->|"bronze, silver, gold"| lake
    ingest -->|"load gold"| pg
    api & mcp & agent -.->|"OpenTelemetry"| lgtm
    agent -.->|"LLM spans"| phoenix

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef wip fill:#fff3cd,stroke:#b8860b,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class browser done
    class api wip
    class cli,mcpclients,mcp,agent,ingest,pg,lake,mongo,lgtm,phoenix,bedrock,sources planned
```

## How to read it
- **There are three entry points:** a browser or curl calls the REST API, the CLI talks to the agent, and MCP clients talk to the MCP server.
- **The MCP server and the agent use each other, on purpose.**
  - MCP clients can call `ask_analyst`, which runs our agent.
  - The agent then calls the data tools the MCP server exposes.
- **Data flows one way:** ingestion jobs fill the lake and Postgres, and the API only reads (see [data pipeline](04-data-pipeline.md)).
- **Dotted arrows are telemetry.** Every block sends traces, metrics and logs, so one question can be followed end to end.
- **Until P10 these blocks are modules of one app.** The arrows between API, MCP and agent can be function calls at first, and become network calls (HTTP/gRPC) when we split them ([ADR-0002](../decisions/0002-modular-monolith-with-hexagonal-modules.md)).
- **Where it runs:** locally in Docker Compose (from 00-04); on AWS ECS Fargate behind a load balancer during Phase 7 study sessions; on local Kubernetes in Phase 12 ([ADR-0007](../decisions/0007-ecs-fargate-deploy-before-kubernetes.md), [deployment-and-scaling](../concepts/deployment-and-scaling.md)).
