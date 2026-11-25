---
title: "00-01 – Repository and learning-docs skeleton"
summary: Created the git repo and the knowledge-base structure (AGENTS.md, CLAUDE.md, Cursor rules, learning/ with templates, roadmap, glossary and the first ADRs) before writing any application code.
tags: [meta, documentation, git]
related_code: [AGENTS.md, CLAUDE.md, .cursor/rules/, learning/]
status: append-only
date: 2026-11-04
---

# 00-01 – Repository and learning-docs skeleton

## Goal
Set up the place where everything we learn will be stored, *before* there is code to explain, so
that every later step has an obvious home for its explanations.

## What we built
- `git init -b main` in `~/projects/github/fastapi` (no commits yet).
- **LLM entry points:**
  - `AGENTS.md`: project map, commands, architecture rules, documentation rules (definition of done), Q&A rules.
  - `CLAUDE.md`: imports `AGENTS.md` with `@AGENTS.md` (one source of truth) and adds Claude-Code-only notes.
  - `.cursor/rules/learning-qa.mdc` (`alwaysApply: true`): how Cursor should answer questions.
  - `.cursor/rules/python.mdc` (applies to `**/*.py`): code conventions.
- **`learning/`:** README (index), `roadmap.md`, `glossary.md`, `troubleshooting.md`, `_templates/`
  (journal, ADR, concept, data-source, walkthrough, runbook, Q&A), and the folders for each doc type.
- **ADRs 0001–0004:** scope and constraints, modular monolith, docs as knowledge base, Python toolchain.

## Why this way
- **AGENTS.md** is a cross-tool convention, so Cursor and other assistants read it; Claude Code reads
  `CLAUDE.md`, which imports it, so there's a single source of truth.
- **Typed docs with frontmatter** instead of one big notes file: retrieval works on chunks, so small
  focused files with a `summary` give an LLM better context (ADR-0003).
- **Living vs append-only**: the history of *why* (journal, ADRs) must never be rewritten; the
  reference docs (concepts) must always match the current code.
- **ADRs from day one** record decisions while the alternatives are still fresh.

## Concepts introduced
- ADRs: [decisions/](../decisions/), template in [_templates/adr.md](../_templates/adr.md)
- The knowledge-base design: [ADR-0003](../decisions/0003-learning-docs-as-llm-knowledge-base.md)

## Commands we ran
```bash
git init -b main      # new repository whose default branch is "main" (GitHub's default)
```

## What went wrong
Nothing in this step.

## Check your understanding
1. Why does `CLAUDE.md` import `AGENTS.md` instead of duplicating its content?
2. What is the difference between a *living* doc and an *append-only* doc? Give an example of each.
3. Why is a stale doc more dangerous for an LLM than a missing doc?
4. When should you write an ADR, and when is a journal entry enough?

## Exercises
- Ask Cursor: "@learning what is the definition of done for a change in this repo?" Does it cite `AGENTS.md`?
- Read ADR-0002 and sketch, on paper, the folders a future `indicators` module would have.
