---
title: "Dev workflow – from editor to commit (and later CI and Docker)"
summary: How dependencies flow (pyproject.toml → uv.lock → .venv) and how code flows (edit → make check → pre-commit hooks → commit → GitHub → CI → Docker image).
tags: [architecture, diagrams, workflow, uv, pre-commit, ci]
related_code: [pyproject.toml, uv.lock, Makefile, .pre-commit-config.yaml]
status: living
last_verified: 2026-11-25
---

# Dev workflow

## How dependencies get from intent to installed

```mermaid
flowchart LR
    pp["pyproject.toml<br/>intent: fastapi >= 0.162"]
    lock["uv.lock<br/>exact versions + hashes"]
    pyv[".python-version<br/>3.14"]
    py["Python 3.14.10<br/>managed by uv"]
    venv[".venv<br/>installed packages"]
    cmds["pytest, ruff, mypy, uvicorn"]

    pp -->|"uv lock / uv add"| lock
    lock -->|"uv sync --frozen"| venv
    pyv -->|"uv python install"| py
    py --> venv
    venv -->|"uv run"| cmds

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    class pp,lock,pyv,py,venv,cmds done
```

## How code gets from the editor to a release

```mermaid
flowchart LR
    edit["Edit code<br/>VS Code / Cursor"]
    check["make check<br/>ruff, mypy, pytest"]
    commit["git commit"]
    hooks{"pre-commit<br/>hooks pass?"}
    repo[("local git repo")]
    gh["GitHub<br/>public repo · 00-05"]
    ci["GitHub Actions CI<br/>same make check · 00-05"]
    image["Docker image<br/>00-04"]

    edit --> check --> commit --> hooks
    hooks -->|"no: fix and retry"| edit
    hooks -->|"yes"| repo
    repo -->|"git push"| gh --> ci --> image

    classDef done fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class edit,check,commit,hooks,repo done
    class gh,ci,image planned
```

The same checks run at three points: in your terminal (`make check`), before each commit (hooks) and in CI.
They all use the versions locked in `uv.lock`, so they can't disagree.
