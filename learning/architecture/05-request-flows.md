---
title: "Request flows – sequence diagrams"
summary: Step-by-step sequence of a request today (GET /livez through uvicorn and FastAPI), the same request inside a test (ASGITransport, no network), and the target flow of a user question through CLI → agent → Bedrock → MCP → API → Postgres.
tags: [architecture, diagrams, sequence, asgi, agent]
related_code: [src/ibge_mcp/main.py, src/ibge_mcp/health/router.py, tests/conftest.py]
status: living
last_verified: 2026-11-25
---

# Request flows

Sequence diagrams read top to bottom: each arrow is a message, solid for a call and dashed for a reply.

## Today: `GET /livez` against the running server

```mermaid
sequenceDiagram
    autonumber
    participant C as curl / browser
    participant U as uvicorn (ASGI server)
    participant F as FastAPI app
    participant R as health router
    C->>U: GET /livez over TCP, port 8000
    U->>F: ASGI call with scope, receive, send
    F->>R: route matched, calls livez()
    R-->>F: HealthStatus(status="ok")
    F-->>U: validated and serialized to JSON
    U-->>C: HTTP 200, body status ok
```

## Today: the same request inside a test (no server, no network)

```mermaid
sequenceDiagram
    autonumber
    participant T as test_health.py
    participant H as httpx AsyncClient
    participant A as ASGITransport
    participant F as FastAPI app
    T->>H: await client.get("/livez")
    H->>A: build request
    A->>F: ASGI call, an in-process function call
    F-->>A: response
    A-->>H: httpx Response
    H-->>T: status 200, JSON body
```

`ASGITransport` takes the place of the network and uvicorn. That's why the tests are fast and need no free port ([testing.md](../concepts/testing.md)).

## Target (P5): a user question, end to end

Tool and endpoint names are illustrative; the real ones come out of Phase 1.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant CLI as ibge_mcp CLI
    participant AG as Agent (PydanticAI)
    participant BR as Bedrock (Claude Haiku)
    participant MCP as MCP server (FastMCP)
    participant API as REST API
    participant DB as PostgreSQL
    User->>CLI: Which SP cities have the highest income?
    CLI->>AG: run(question)
    AG->>BR: question + list of available tools
    BR-->>AG: tool call top_municipalities(indicator, uf=SP)
    AG->>MCP: call tool
    MCP->>API: GET /v1/indicators/... with JWT
    API->>DB: aggregate SQL with LIMIT 10
    DB-->>API: 10 rows
    API-->>MCP: JSON
    MCP-->>AG: tool result
    AG->>BR: tool result
    BR-->>AG: final answer as structured output
    AG-->>CLI: validated Pydantic object
    CLI-->>User: answer + sources + year
    Note over AG,BR: usage limits and timeouts stop runaway loops
```
