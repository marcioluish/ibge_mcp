---
title: "Data pipeline – from public sources to answers"
summary: Phase 1 discovery flow (samples → DuckDB profiling → data-source cards → endpoint brainstorm) and the Phase 2 medallion pipeline (sources → bronze → silver → gold in MinIO → PostgreSQL → API).
tags: [architecture, diagrams, data, data-lake, medallion]
status: living
last_verified: 2026-11-25
---

# Data pipeline

## Phase 1: discovery (understand the data before designing anything)

```mermaid
flowchart LR
    sources["Public sources<br/>IBGE, INEP, RAIS"]
    local[("data/ folder<br/>git-ignored")]
    duck["DuckDB<br/>profiling: schema, size,<br/>keys, nulls"]
    cards["learning/data-sources/<br/>one card per dataset"]
    brainstorm["Brainstorm together<br/>questions → endpoints"]

    sources -->|"download samples"| local --> duck --> cards --> brainstorm

    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class sources,local,duck,cards,brainstorm planned
```

## Phase 2: the medallion pipeline

```mermaid
flowchart LR
    subgraph src["Public sources"]
        ibge["IBGE<br/>API + files"]
        inep["INEP<br/>microdata CSV"]
        rais["RAIS<br/>compressed archives"]
    end

    subgraph lake["Data lake: MinIO, S3 API"]
        bronze[("bronze<br/>raw, exactly as downloaded")]
        silver[("silver<br/>clean Parquet, typed,<br/>partitioned by year")]
        gold[("gold<br/>aggregates per<br/>municipality and year")]
    end

    pg[("PostgreSQL<br/>star schema")]
    duck["DuckDB<br/>heavy and ad-hoc queries"]
    api["REST API"]

    ibge & inep & rais -->|"download"| bronze
    bronze -->|"clean and type"| silver
    silver -->|"aggregate and join<br/>on IBGE code"| gold
    gold -->|"load"| pg
    pg -->|"fast lookups"| api
    silver & gold -.-> duck
    duck -.->|"large scans"| api

    classDef planned fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 3,color:#424242
    class ibge,inep,rais,bronze,silver,gold,pg,duck,api planned
```

## Why three layers (medallion)
- **Bronze** keeps the raw file. If a cleaning bug is found, we re-process without re-downloading GBs.
- **Silver** holds one clean, typed, columnar version (Parquet), so later steps never parse CSV quirks again.
- **Gold** holds small, query-ready tables keyed by the **7-digit IBGE municipality code**, the key that lets income, education and health data be joined.
- **Postgres only receives gold.** It serves fast, indexed lookups to the API; the GB-scale data stays in the lake, where DuckDB scans it.
