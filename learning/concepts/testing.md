---
title: Testing – pytest, async tests and in-process API tests
summary: pytest with pytest-asyncio (auto mode) and coverage; API tests call the ASGI app in-process through httpx's ASGITransport. Tests are split into unit/ and api/; integration tests with real containers come in Phase 2.
tags: [testing, pytest, httpx, coverage]
related_code: [tests/, pyproject.toml]
status: living
last_verified: 2026-11-25
---

# Testing

## Test taxonomy (the "pyramid")
| Folder | What | Speed | Exists since |
|---|---|---|---|
| `tests/unit/` | Pure logic, no I/O (settings validation, domain rules) | ms | 00-02 |
| `tests/api/` | HTTP behaviour of the app, called **in-process** (no server, no network) | ms | 00-02 |
| `tests/integration/` | Real Postgres/MongoDB/MinIO in throwaway containers (testcontainers) | seconds | Phase 2 |
| e2e / evals / load | The whole stack; LLM quality; performance | minutes | Phases 5–7 |

Many fast tests at the bottom, few slow ones at the top.

## How we use it (patterns in this repo)

### In-process API client
`tests/conftest.py` defines a `client` fixture:
```python
app = create_app()
async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
    yield c
```
`ASGITransport` makes httpx call the ASGI app *directly*, as a function call, instead of over a socket.
It is fast, needs no free port, and still runs the whole FastAPI stack (routing, validation, serialization).
Each test gets a fresh app thanks to the app factory.

### Async tests
`asyncio_mode = "auto"` (in `pyproject.toml`) lets pytest-asyncio run every `async def test_...`
on an event loop, with no decorator needed.

### Parametrize
```python
@pytest.mark.parametrize("path", ["/livez", "/readyz"])
```
One test function, several cases, each reported separately.

### Arrange / Act / Assert
Tests are written in three blocks separated by blank lines: prepare, execute one thing, check.

### Isolation from your machine
- `Settings(_env_file=None)` ignores your local `.env`.
- `monkeypatch.setenv` sets env vars only for the duration of one test.

### Coverage
`make test` runs `pytest --cov` (branch coverage, missing lines shown). Coverage tells you what was
*executed*, not what was *verified*: it's a flashlight, not a goal.

## Learn more
- https://docs.pytest.org/en/stable/how-to/fixtures.html
- https://fastapi.tiangolo.com/advanced/async-tests/
