---
title: Architecture diagrams – index and legend
summary: Block and sequence diagrams of the whole project (C4 levels, data pipeline, request flows, dev workflow), written in Mermaid and colored by build status so they also show progress.
tags: [architecture, diagrams, mermaid, c4, index]
status: living
last_verified: 2026-11-25
---

# Architecture diagrams

Diagrams are written in **Mermaid**: text inside markdown that GitHub renders as a diagram, and that
an LLM (Cursor) can read and reason about. Why: [ADR-0005](../decisions/0005-diagrams-as-code-with-mermaid.md).

## Reading order: zoom in, level by level (C4 model)

| # | Diagram | Question it answers |
|---|---|---|
| 1 | [System context](01-system-context.md) | Who uses the system, and what external systems does it depend on? |
| 2 | [Containers](02-containers.md) | What are the running blocks (API, MCP, agent, databases...) and how do they talk? **The big-picture map.** |
| 3 | [Code structure](03-code-structure.md) | How is the code inside the app organized (modules, hexagonal layers)? |
| 4 | [Data pipeline](04-data-pipeline.md) | How does public data become answers (sources → lake → Postgres → API)? |
| 5 | [Request flows](05-request-flows.md) | What happens, step by step, during a request? (sequence diagrams) |
| 6 | [Dev workflow](06-dev-workflow.md) | How does code go from the editor to a commit (and later to CI and Docker)? |

The phase-by-phase progress diagram lives in [roadmap.md](../roadmap.md).

## Legend (used in every diagram)

| Style | Meaning |
|---|---|
| Green, solid border | **Built**: exists and works today |
| Yellow, solid border | **In progress**: partially built, or the current phase |
| Grey, dashed border | **Planned**: not built yet; the label says in which phase (`P3` = Phase 3) |

Solid arrows are calls or data flow; dotted arrows are optional or observability flows.

## How to view them
- **GitHub** renders Mermaid natively.
- **VS Code / Cursor**: the built-in markdown preview (`Ctrl+Shift+V`) needs the extension
  *Markdown Preview Mermaid Support* (`bierner.markdown-mermaid`).
- **Quick experiments**: paste a block into https://mermaid.live.

## Keeping them true
These are **living** docs. When a block changes status or a new block or arrow appears, update the
diagram in the same commit (see the definition of done in `AGENTS.md`). The C4 diagrams show the
**target** architecture, colored by status; they are not a snapshot of today only.
