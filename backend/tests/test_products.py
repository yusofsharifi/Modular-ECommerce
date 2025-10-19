import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.session import engine
from app.models.base import Base

@pytest.fixture(scope="session", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

def test_product_list_filters(client):
    # Add products (assuming admin endpoint for simplicity)
    prod1 = {
        "title": "Laptop A",
        "slug": "laptop-a",
        "description": "A laptop",
        "base_price": 1000,
        "brand_id": 1
    }
    prod2 = {
        "title": "Laptop B",
        "slug": "laptop-b",
        "description": "B laptop",
        "base_price": 2000,
        "brand_id": 2
    }
    client.post("/admin/products", json=prod1)
    client.post("/admin/products", json=prod2)
    # Filter by min price
    resp = client.get("/api/v1/products", params={"min_price": 1500})
    assert resp.status_code == 200
    items = resp.json()["items"]
    assert all(prod["base_price"] >= 1500 for prod in items)
    # Search by query
    resp = client.get("/api/v1/products", params={"q": "Laptop"})
    assert resp.status_code == 200
    items = resp.json()["items"]
    assert len(items) >= 2