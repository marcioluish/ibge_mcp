import pytest
from httpx import AsyncClient


@pytest.mark.parametrize("path", ["/livez", "/readyz"])
async def test_probe_returns_ok(client: AsyncClient, path: str) -> None:
    response = await client.get(path)

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_probes_are_documented_in_openapi(client: AsyncClient) -> None:
    response = await client.get("/openapi.json")

    paths = response.json()["paths"]
    assert {"/livez", "/readyz"} <= paths.keys()
