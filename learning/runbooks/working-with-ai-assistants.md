---
title: "Runbook: working with AI assistants (sessions, models, context)"
summary: One Claude Code session per roadmap step, started from the repo folder with a short starter prompt; the journal is the handoff between sessions. Which model and effort to use for each kind of work, and how to use Cursor for Q&A.
tags: [runbook, claude-code, cursor, workflow, llm]
related_code: [AGENTS.md, CLAUDE.md, .cursor/rules/]
status: living
last_verified: 2026-12-07
---

# Runbook: working with AI assistants

## Why sessions must stay small
Every message re-sends the **whole conversation** to the model. A cached prefix is cheaper but not free,
and after a pause the cache expires and the next message reprocesses everything at full cost.
Long contexts also dilute attention: old, irrelevant details compete with the current task.
Switching model mid-session is costly too, because the cache is per model and the new model re-reads everything uncached.

**This repo is designed so chats are disposable.** The knowledge lives in `learning/` (journal, ADRs,
concepts), not in chat history. A new session needs only `AGENTS.md` (loaded automatically through
`CLAUDE.md`), `learning/roadmap.md` and the latest journal entry.

## Session lifecycle: one session per roadmap step

1. **Start from the repo folder**, so `CLAUDE.md` loads and sessions are grouped under this project:
   ```bash
   cd ~/projects/github/ibge_mcp
   claude -n "00-04 docker" --model sonnet --effort high
   ```
   In VS Code: open `~/projects/github/ibge_mcp` as the workspace folder (not a parent folder).
2. **Starter prompt** (copy and adjust the step id):
   > Implement step 00-04 from learning/roadmap.md. Read the latest journal entry first. Propose a short
   > plan before writing code, explain each part as you go, and follow the definition of done in AGENTS.md.
3. **During the step**
   - Use `/context` to see how full the context is.
   - Use `/compact <what to keep>` if the step gets long, e.g. `/compact keep the decisions and open errors`.
   - For bigger steps, ask for a plan first (plan mode: `Shift+Tab`).
4. **End of step**: check that the journal entry, concept docs, ADRs, diagrams and roadmap were updated.
   Then commit (Claude Code commits only when you say so).
5. **Next step: a new session** (or `/clear` in the same window). Don't fork a big session: a fork copies the whole conversation.

Many old sessions in `/resume` is fine; you never need to reopen them, because the journal is the record.
Naming them (`-n "00-04 docker"`) makes them easy to find if you ever do.

## Which model and effort

| Work | Where | Model / effort |
|---|---|---|
| Routine implementation (Docker, CI, endpoints, migrations, tests, docs) | Claude Code | **Sonnet 5.5, high** |
| Design-heavy steps (data modelling in P1/P2, agent design in P5, AWS deploy design in P7, service split in P10) | Claude Code | **Opus 5.5, high** |
| Stuck on a hard bug after one or two attempts | Claude Code, new session | Opus 5.5, high; xhigh only if still stuck |
| Small mechanical edits (rename, typo, one-line fix) | Claude Code | Haiku 5.5 |
| Questions: "why is this code like this?", "explain X", quizzes | **Cursor (Ask mode)** | any capable model |

Higher effort means more thinking tokens. xhigh/max pay off on genuinely hard problems, not on writing a Dockerfile.
Pick the model **when the session starts**, not halfway through.

## Cursor for Q&A
- Cursor reads `AGENTS.md` and `.cursor/rules/*.mdc` automatically, so **no `cursor.md` is needed**:
  a second entry file would duplicate `AGENTS.md` and drift.
- Use **Ask mode** for questions (read-only); Agent mode can edit files.
- One chat per topic; start with `@learning` or `@<file>` to point at the right docs.
- Any model works because the context comes from the docs. Fast-moving libraries (FastMCP, PydanticAI,
  Bedrock) may be newer than the model's training data: add their official docs to Cursor's **@Docs**,
  and trust `learning/concepts/` over the model's memory.
- Good answers: ask Cursor to save them with `_templates/qa.md` into `learning/qa/`.

## Context hygiene (for the assistant, and for you)
- Point at files instead of pasting their contents.
- Keep command output short (`| tail`, `| grep`); one failing command repeated over many files can flood the context.
- Ask one thing at a time; a step is the unit of work.
