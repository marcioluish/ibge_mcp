---
title: "ADR-0003 – learning/ docs double as a knowledge base for LLM Q&A"
summary: Explanations are stored as structured markdown in learning/, written to be useful to humans and to LLM retrieval (Cursor), with entry points in AGENTS.md, CLAUDE.md and .cursor/rules.
tags: [adr, documentation, meta]
related_code: [AGENTS.md, CLAUDE.md, .cursor/rules/, learning/]
status: append-only
adr_status: accepted
date: 2026-11-04
---

# ADR-0003 – learning/ docs double as a knowledge base for LLM Q&A

## Context
The owner learns by building and asks many questions. Asking them all in Claude Code is expensive;
Cursor is cheaper for Q&A but lacks the context of *why* things were done. Code shows *what*; the
reasoning (alternatives, trade-offs, mistakes) gets lost unless written down. Also, fast-moving
libraries (FastMCP, PydanticAI, Bedrock) may be newer than an LLM's training data.

## Options considered
1. **No docs; ask the LLM every time.** Costly, inconsistent, and the LLM may invent outdated APIs.
2. **A single long NOTES.md.** Easy to start, but it becomes unsearchable and retrieval pulls irrelevant chunks.
3. **Structured knowledge base:** typed docs (journal, ADR, concept, data-source, walkthrough,
   runbook, Q&A) with frontmatter, plus LLM entry points.

## Decision
Option 3:
- `AGENTS.md` is the single entry point for any assistant; `CLAUDE.md` imports it (`@AGENTS.md`);
  `.cursor/rules/learning-qa.mdc` tells Cursor to answer from `learning/` and cite files.
- Doc types and templates live in `learning/_templates/`; every doc has frontmatter (`summary`,
  `tags`, `related_code`, `status`, `last_verified`).
- **Living** docs (concepts, walkthroughs, runbooks) must match the code and are updated in the
  same commit. **Append-only** docs (journal, ADRs, Q&A) are history and are never rewritten.
- Division of labour: Claude Code writes the project-specific docs right after implementing, while the
  context is fresh. Cursor answers questions, can draft generic primers, and good answers are saved to `qa/`.
- The journal doubles as a handoff between Claude Code sessions: a new session reads `AGENTS.md` and
  the latest entry instead of re-discovering the project.

## Consequences
- Every step costs some extra writing, which is the price of the learning goal and of cheap Q&A later.
- The main risk is **stale docs** (an LLM answers confidently from outdated text). The
  "same commit" rule, `last_verified`, and append-only history are the mitigations.
