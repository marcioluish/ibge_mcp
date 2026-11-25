---
title: "ADR-0002 – Start as a modular monolith with hexagonal modules"
summary: One deployable app split into feature modules with ports-and-adapters inside each one, so services can be extracted later (Phase 9) at low cost.
tags: [adr, architecture]
related_code: [src/brdata/]
status: append-only
adr_status: accepted
date: 2026-11-04
---

# ADR-0002 – Start as a modular monolith with hexagonal modules

## Context
The end goal includes microservices (data API, MCP server, agent) talking over HTTP/gRPC. But
microservices from day one multiply the moving parts (networking, deployment, distributed tracing,
versioned contracts) before there is any functionality to justify them, which is a bad trade for learning.

## Options considered
1. **Microservices from day one.** Realistic, but slow to start and every concept arrives at once.
2. **Plain monolith.** Fastest to start, but boundaries blur and splitting later is painful.
3. **Modular monolith + hexagonal modules.** One app and one deploy, with strict module boundaries;
   each module separates domain logic from I/O adapters.

## Decision
Option 3. Code lives in one package, `src/brdata/`, with one sub-package per feature module (e.g.
`indicators/`, `agent/`, later `ingestion/`). Inside a module:

```
<module>/
  domain/        # pure Python: entities, value objects, rules. No framework imports.
  application/   # use cases + ports (Protocols) the use cases need (e.g. a repository)
  adapters/      # implementations: http (FastAPI router), mcp (FastMCP tools), grpc, db
```

`main.py` is the composition root: it is the only place that connects adapters to ports.
Cross-cutting infrastructure (settings, health, later logging/telemetry) sits at the package root.

## Consequences
- The same use case can be exposed via REST, MCP and gRPC by adding adapters, without duplicating logic.
- Extracting a module into its own service (Phase 9) is mostly moving a folder plus adding a network adapter.
- It takes discipline: domain code must not import adapters. We will enforce this with
  `import-linter` contracts once the first real module exists.
- Small modules can be lighter (not every module needs all three layers); we add layers when they pay off.
