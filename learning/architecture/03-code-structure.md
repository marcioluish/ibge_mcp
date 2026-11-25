---
title: "C4 level 3 – Code structure inside the app"
summary: The current files in src/ibge_mcp and how they connect, the hexagonal shape every feature module will follow (inbound adapters → application → domain ← outbound adapters), and the planned modules.
tags: [architecture, diagrams, c4, components, hexagonal]
related_code: [src/ibge_mcp/]
status: living
last_verified: 2026-11-25
---

# C4 level 3 – Code structure

## Today: what exists in `src/ibge_mcp`

```mermaid
flowchart TB
    uvicorn["uvicorn<br/>ASGI server"]
    tests["tests/conftest.py<br/>httpx ASGITransport"]

    subgraph pkg["src/ibge_mcp"]
        main["main.py<br/>create_app: composition root"]
        settings["settings.py<br/>Settings, get_settings"]
        health["health/router.py<br/>GET /livez, GET /readyz"]
        init["__init__.py<br/>__version__"]
    end

    env[".env / IBGE_MCP_* env vars"]

    uvicorn -->|"--factory calls create_app"| main
    tests -->|"calls create_app"| main
    main --> settings
    main -->|"include_router"| health
    main --> init
    settings -->|"reads"| env

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    class uvicorn,tests,main,settings,health,init,env done
```

`main.py` is the only file that knows about all the others. Nothing imports `main.py` except the
entry points (uvicorn and the tests).

## The shape of every feature module (hexagonal, ADR-0002)

```mermaid
flowchart LR
    subgraph inbound["Inbound adapters: how the world calls us"]
        http["adapters/http<br/>FastAPI router"]
        mcpa["adapters/mcp<br/>FastMCP tools"]
        grpca["adapters/grpc<br/>gRPC servicer"]
    end

    subgraph core["Module core: no framework imports"]
        appl["application<br/>use cases + ports"]
        domain["domain<br/>entities, rules"]
    end

    subgraph outbound["Outbound adapters: how we call the world"]
        pgrepo["adapters/db<br/>Postgres repository"]
        lakerepo["adapters/lake<br/>DuckDB repository"]
    end

    http --> appl
    mcpa --> appl
    grpca --> appl
    appl --> domain
    pgrepo -.->|"implements a port"| appl
    lakerepo -.->|"implements a port"| appl

    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class http,mcpa,grpca,appl,domain,pgrepo,lakerepo planned
```

**The dependency rule: every arrow points toward the core.**
- Inbound adapters call use cases.
- Outbound adapters implement *ports*: interfaces declared by the application layer, such as "a repository that returns indicators".
- The core never imports FastAPI, FastMCP, gRPC or DB drivers, so the same use case serves REST, MCP and gRPC, and tests can swap the DB adapter for an in-memory fake.

## Planned modules

Names are tentative; Phase 1 (data discovery) decides the real ones.

```mermaid
flowchart TB
    main["main.py<br/>composition root"]
    main --> health["health<br/>P0"]
    main --> auth["auth<br/>OAuth2 / JWT · P3"]
    main --> indicators["indicators<br/>municipal data queries · P3"]
    main --> mcpmod["mcp<br/>tool definitions · P4"]
    main --> agentmod["agent<br/>PydanticAI · P5"]
    ingestion["ingestion<br/>batch jobs, separate entry point · P2"]
    ingestion -.->|"shares settings"| settings["settings"]

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class main,health,settings done
    class auth,indicators,mcpmod,agentmod,ingestion planned
```
