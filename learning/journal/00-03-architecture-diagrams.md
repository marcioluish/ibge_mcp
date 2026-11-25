---
title: "00-03 – Architecture diagrams in Mermaid"
summary: Added learning/architecture/ with C4 diagrams (system context, containers, code structure), data-pipeline, request-flow and dev-workflow diagrams, plus a phase-progress diagram in the roadmap, all colored by build status.
tags: [documentation, diagrams, mermaid, c4, architecture]
related_code: [learning/architecture/, learning/roadmap.md]
status: append-only
date: 2026-11-04
---

# 00-03 – Architecture diagrams in Mermaid

## Goal
See the whole project at once, the blocks, how they connect and what's built so far, and keep that
picture up to date as the project grows.

## What we built
- [`learning/architecture/`](../architecture/README.md), with a legend and a reading order:
  1. [System context](../architecture/01-system-context.md): the system as one box, its users and external systems.
  2. [Containers](../architecture/02-containers.md): **the big-picture map** of every runtime block.
  3. [Code structure](../architecture/03-code-structure.md): today's files, the hexagonal module shape, and the planned modules.
  4. [Data pipeline](../architecture/04-data-pipeline.md): Phase 1 discovery and the Phase 2 medallion pipeline.
  5. [Request flows](../architecture/05-request-flows.md): sequence diagrams of `GET /livez` (server and test) and a future user question.
  6. [Dev workflow](../architecture/06-dev-workflow.md): dependencies (pyproject → lock → venv) and code (edit → hooks → CI).
- A progress diagram at the top of [roadmap.md](../roadmap.md).
- [ADR-0005](../decisions/0005-diagrams-as-code-with-mermaid.md), and new glossary terms (C4, container, Mermaid, port, ...).
- Renumbered phase 0: Docker is now 00-04 and GitHub + CI is 00-05.

## Why this way
- **Mermaid, not images**: text that GitHub renders, that diffs cleanly, and that Cursor can read (ADR-0005).
- **The C4 model** gives a standard way to zoom: context → containers → components/code. Each level
  answers a different question instead of one giant diagram trying to answer all of them.
- **Target architecture colored by status** instead of today's snapshot: you see the destination and
  how far along we are in the same picture.
- **Sequence diagrams for flows**: block diagrams show *structure*; sequence diagrams show *order in time*,
  which is how you understand ASGI today and the agent loop later.

## Concepts introduced
C4 model, sequence diagrams, medallion layers, ports and adapters: see [glossary](../glossary.md) and
[architecture/README.md](../architecture/README.md).

## Commands we ran
```bash
# Syntax-check every diagram (scratch tooling outside the repo, in /tmp):
npm install @mermaid-js/mermaid-cli   # the official Mermaid CLI (and the mermaid parser it ships)
node parse-all.mjs <blocks-dir>       # small script calling mermaid.parse() on each block: 13/13 OK
```

## What went wrong
Rendering with the Mermaid CLI (`mmdc`) needs a headless Chrome:
1. The download failed with *"no zip archiver is available"*: `unzip` isn't installed. We worked around it with the `yauzl` npm package.
2. Chrome then failed with *"libasound.so.2: cannot open shared object file"*: it needs system libraries that require `sudo apt install`.
3. Running the official `minlag/mermaid-cli` Docker image would have worked, but the assistant's permission
   policy blocked running an external image without your explicit OK.

Final approach: a **syntax check** with `mermaid.parse()` in Node (no browser), stubbing the DOMPurify
HTML sanitizer, which needs a browser and only matters for rendering. A deliberately broken diagram was rejected,
which proves the check isn't vacuous. Real rendering will be validated in CI (00-05), where Chrome works out of the box.

## Check your understanding
1. What question does each C4 level answer? Why not one diagram with everything?
2. In the containers map, the MCP server and the agent point at each other. Why isn't that a mistake?
3. In the hexagonal diagram, why do the outbound adapters point *toward* the application layer?
4. Compare the two `/livez` sequence diagrams: which participants disappear in the test, and why is that useful?
5. Why does Postgres receive only the *gold* layer?

## Exercises
- Install the *Markdown Preview Mermaid Support* extension and open `02-containers.md` in preview (`Ctrl+Shift+V`).
- Paste the containers diagram into https://mermaid.live and move `P0` from yellow to green to see how the classes work.
- Ask Cursor: "@learning/architecture which blocks does a user question pass through, in order?"
