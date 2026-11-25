@AGENTS.md

## Claude Code specifics

- The owner asks most questions in Cursor to save Claude Code credits. Claude Code implements and
  writes the project-specific docs (journal, ADRs, walkthroughs) while the context is fresh.
- Work in small steps and stop after each one, so the owner can review it and ask questions.
- Explain each step in the reply; the durable explanation goes into the journal entry.
- Never commit, push, or create remote resources (GitHub, AWS) without the owner's explicit OK.
- Save context: read only the docs the step needs (AGENTS.md, roadmap, latest journal, relevant concepts),
  keep command output short (`tail`, `grep`), and stop retrying a failing approach after two attempts.
