---
title: Learning knowledge base – index
summary: How the learning/ folder is organized, the suggested reading order, and how to use it with Cursor.
tags: [index, meta]
status: living
last_verified: 2026-11-25
---

# Learning knowledge base

This folder is written for **two readers**: you, while learning, and an LLM (Cursor, Claude Code)
answering your questions. One topic per file, descriptive headings, sections that make sense on
their own, and code paths linked, so that both humans and retrieval find the right piece.
Why this exists: [ADR-0003](decisions/0003-learning-docs-as-llm-knowledge-base.md).

## Suggested reading order

1. [roadmap.md](roadmap.md): where we are and where we're going.
2. [architecture/](architecture/README.md): diagrams of the whole system, colored by progress.
3. [decisions/](decisions/): *why* the project looks the way it does (start with ADR-0001).
4. [journal/](journal/), in order: what was built at each step, why, and what went wrong.
5. [concepts/](concepts/): reference for each tool, read when a journal entry links to one.
6. [glossary.md](glossary.md): whenever a term is unfamiliar.

## What lives where

| Folder / file | Kind | Status | Contents |
|---|---|---|---|
| [roadmap.md](roadmap.md) | plan | living | Phases and steps with checkboxes |
| [glossary.md](glossary.md) | reference | living | One-line definitions |
| [architecture/](architecture/README.md) | reference | living | Mermaid diagrams: C4 levels, data pipeline, request flows, dev workflow |
| [journal/](journal/) | history | append-only | One entry per step: goal, what, why, commands, mistakes, exercises |
| [decisions/](decisions/) | history | append-only | ADRs: context, options, decision, consequences |
| [concepts/](concepts/) | reference | living | One file per tool/topic, with the patterns *this repo* uses |
| [walkthroughs/](walkthroughs/) | reference | living | Annotated tours of important code ("why this code looks like this") |
| [data-sources/](data-sources/) | reference | living | One card per dataset: URL, license, format, size, columns, gotchas |
| [runbooks/](runbooks/) | how-to | living | Step-by-step operational procedures |
| [troubleshooting.md](troubleshooting.md) | reference | living | Error → cause → fix |
| [qa/](qa/) | history | append-only | Good Q&As worth keeping |
| [_templates/](_templates/) | meta | living | Templates for every doc type above |

**Living** docs must match the current code (they are updated in the same commit as the code).
**Append-only** docs are history: they are never rewritten, only superseded.

## Frontmatter convention

Every doc starts with:

```yaml
---
title: ...
summary: one or two sentences (used by humans and by retrieval)
tags: [topic, topic]
related_code: [src/ibge_mcp/..., pyproject.toml]   # optional
status: living | append-only
last_verified: YYYY-MM-DD                        # living docs: date the content was checked against the code
---
```

## Using this with Cursor

- The rule in `.cursor/rules/learning-qa.mdc` tells Cursor to answer from these docs and cite them.
- Point it at the folder explicitly: `@learning how does settings loading work?`
- Add the official docs of the libraries to Cursor's **@Docs** (FastAPI, Pydantic, uv, and later
  FastMCP and PydanticAI), so it doesn't answer from outdated memory.
- Ask for a quiz: "quiz me on journal 00-02".
- Save a good answer: "save this as a Q&A" (it uses `_templates/qa.md`).
