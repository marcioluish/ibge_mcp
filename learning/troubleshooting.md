---
title: Troubleshooting
summary: Errors we actually hit, with cause and fix. Grows every time something breaks.
tags: [troubleshooting, errors]
status: living
last_verified: 2026-11-04
---

# Troubleshooting

Format: one `##` section per error, headed by the error message (searchable), then **Cause** and **Fix**.

## Editor shows "Package `fastapi` is not installed in the selected environment"

**Cause:** VS Code/Cursor is using a different Python interpreter (e.g. the system `/usr/bin/python3`),
not the project's `.venv`.
**Fix:** Command Palette → "Python: Select Interpreter" → `./.venv/bin/python`. Run `make install`
first if `.venv` doesn't exist.

## Markdown preview shows Mermaid code instead of a diagram (VS Code / Cursor)

**Cause:** the built-in markdown preview doesn't render Mermaid.
**Fix:** install the extension *Markdown Preview Mermaid Support* (`bierner.markdown-mermaid`). GitHub
renders Mermaid without any setup.

## Mermaid CLI: "no zip archiver is available" / "libasound.so.2: cannot open shared object file"

**Cause:** `mmdc` renders with a headless Chrome. Downloading it needs `unzip`, and running it needs
system libraries (audio, graphics) that a minimal WSL Ubuntu doesn't have.
**Fix:** install them (`sudo apt install unzip libasound2t64 ...`), render with the `minlag/mermaid-cli`
Docker image, or do a syntax-only check with `mermaid.parse()` in Node (journal 00-03). CI will do full rendering.
