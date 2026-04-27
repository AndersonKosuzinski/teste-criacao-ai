import pytest
import pytest_asyncio
import httpx

from src.sync_api.main import app as sync_app
from src.sync_api.routers.items import items_db


@pytest.fixture(autouse=True)
def clear_items():
    items_db.clear()
    yield
    items_db.clear()


@pytest.fixture
def transport():
    return httpx.ASGITransport(app=sync_app)


@pytest_asyncio.fixture
async def client(transport):
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


# ---------- Health Checks ----------

@pytest.mark.asyncio
async def test_root(client):
    resp = await client.get("/")
    assert resp.status_code == 200
    data = resp.json()
    assert "message" in data


@pytest.mark.asyncio
async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["mode"] == "sync"


# ---------- Items CRUD ----------

@pytest.mark.asyncio
async def test_list_items_empty(client):
    resp = await client.get("/items/")
    assert resp.status_code == 200
    assert resp.json() == []


@pytest.mark.asyncio
async def test_create_item(client):
    payload = {"name": "Item 1", "description": "Descrição do item 1"}
    resp = await client.post("/items/", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Item 1"
    assert data["description"] == "Descrição do item 1"
    assert "id" in data
    assert len(data["id"]) == 8


@pytest.mark.asyncio
async def test_get_item(client):
    payload = {"name": "Item 2", "description": "Descrição do item 2"}
    create_resp = await client.post("/items/", json=payload)
    item_id = create_resp.json()["id"]

    resp = await client.get(f"/items/{item_id}")
    assert resp.status_code == 200
    assert resp.json()["name"] == "Item 2"


@pytest.mark.asyncio
async def test_get_item_not_found(client):
    resp = await client.get("/items/inexiste")
    assert resp.status_code == 404


@pytest.mark.asyncio
async def test_delete_item(client):
    payload = {"name": "Item 3", "description": "Será removido"}
    create_resp = await client.post("/items/", json=payload)
    item_id = create_resp.json()["id"]

    resp = await client.delete(f"/items/{item_id}")
    assert resp.status_code == 204

    resp = await client.get(f"/items/{item_id}")
    assert resp.status_code == 404


@pytest.mark.asyncio
async def test_delete_item_not_found(client):
    resp = await client.delete("/items/inexiste")
    assert resp.status_code == 404


@pytest.mark.asyncio
async def test_list_items_after_create(client):
    await client.post("/items/", json={"name": "A", "description": "a"})
    await client.post("/items/", json={"name": "B", "description": "b"})

    resp = await client.get("/items/")
    assert resp.status_code == 200
    assert len(resp.json()) == 2


# ---------- Performance ----------

@pytest.mark.asyncio
async def test_slow_endpoint(client):
    resp = await client.get("/slow?ms=10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["slept_ms"] == 10
    assert data["mode"] == "sync"
