---
title: "ADR-0005 – Architecture diagrams as code (Mermaid, C4 levels, status colors)"
summary: Diagrams are Mermaid text blocks inside markdown, organized by C4 zoom levels, colored by build status (built / in progress / planned), and updated in the same commit as the code.
tags: [adr, documentation, diagrams, mermaid, c4]
related_code: [learning/architecture/, learning/roadmap.md]
status: append-only
adr_status: accepted
date: 2026-11-04
---

# ADR-0005 – Architecture diagrams as code

## Context
The owner wants block diagrams to understand the project as a whole and to see progress. The
diagrams must also be readable by Cursor (ADR-0003) and stay in sync with a codebase that changes at every step.

## Options considered
1. **Image files** (draw.io, Excalidraw exports): pretty and free-form, but an LLM can't read them reliably,
   diffs are meaningless, and they go stale silently.
2. **Diagram-as-code tools that need a build step** (PlantUML, Structurizr): powerful, especially for C4,
   but GitHub doesn't render them natively, so you need a server or CI to see the result.
3. **Mermaid in markdown:** GitHub renders it natively, VS Code/Cursor render it with an extension, it is
   plain text (readable by LLMs, reviewable in diffs), and it covers flowcharts and sequence diagrams.

## Decision
Option 3, with these conventions:
- **C4 levels** for structure: 1 system context, 2 containers (the big-picture map), 3 code structure.
  Data pipeline, request-flow (sequence) and dev-workflow diagrams complement them.
- Diagrams show the **target** architecture, **colored by status**: green = built, yellow = in progress,
  grey dashed = planned, with the phase in the label (`P3`). This turns them into progress maps.
- They live in `learning/architecture/` (living docs) plus a phase-progress diagram in `roadmap.md`.
- They are updated in the same commit as the code they describe (definition of done in `AGENTS.md`).

## Consequences
- Progress is visible at a glance, and Cursor can answer "what talks to what?" from text.
- Mermaid's automatic layout limits how precisely things can be placed; very large diagrams get
  messy, so we keep one diagram per question and split rather than grow.
- Status colors add upkeep: each step must recolor the blocks it changes.
- Mermaid syntax errors only show when rendered; CI will validate the diagrams (step 00-05).
