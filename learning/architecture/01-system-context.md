---
title: "C4 level 1 – System context"
summary: The ibge_mcp system as one box, the people and clients that use it (CLI, MCP Inspector, Cursor, browser), and the external systems it depends on (AWS Bedrock, Brazilian public data sources).
tags: [architecture, diagrams, c4, context]
status: living
last_verified: 2026-11-25
---

# C4 level 1 – System context

The most zoomed-out view: the whole system is a single box. Its insides come in [level 2](02-containers.md).

```mermaid
flowchart LR
    you["You<br/>developer and analyst"]

    subgraph clients["Clients"]
        browser["Browser / curl<br/>Swagger UI"]
        cli["ibge_mcp CLI<br/>P5"]
        inspector["MCP Inspector<br/>P4"]
        cursor["Cursor as MCP client<br/>P4"]
    end

    ibge_mcp["ibge_mcp system<br/>REST API + MCP server + LLM agent<br/>over Brazilian municipal data"]

    bedrock["AWS Bedrock<br/>Claude Haiku<br/>P5"]
    sources["Brazilian public data<br/>IBGE, INEP, RAIS, DATASUS<br/>P1"]

    you --> browser & cli & inspector & cursor
    browser -->|"HTTP"| ibge_mcp
    cli -->|"in-process / HTTP"| ibge_mcp
    inspector -->|"MCP"| ibge_mcp
    cursor -->|"MCP"| ibge_mcp
    ibge_mcp -->|"LLM calls"| bedrock
    ibge_mcp -->|"downloads"| sources

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef wip fill:#fff3cd,stroke:#b8860b,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class you,browser done
    class ibge_mcp wip
    class cli,inspector,cursor,bedrock,sources planned
```

## Notes
- **Only one external system costs money:** Bedrock, billed per token from Phase 5 on. Everything else runs locally ([ADR-0001](../decisions/0001-project-scope-and-constraints.md)).
- **Cursor plays two roles.** It's where you ask questions about the code (Q&A), and from Phase 4 on it can also call our MCP tools.
- **Today the system is only a FastAPI app with health endpoints**, which is why it's yellow.
