import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.session import engine, AsyncSessionLocal
from app.models.base import Base
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

@pytest.fixture(scope="session", autouse=True)
def setup_db():
    # Create tables
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

def test_register_login_refresh_flow(client):
    register_data = {
        "name": "Test User",
        "email": "test@example.com",
        "phone": "09123456789",
        "password": "testpass123"
    }
    # Register
    resp = client.post("/auth/register", json=register_data)
    assert resp.status_code == 200
    user_id = resp.json()["id"]

    # Login
    login_data = {
        "email": "test@example.com",
        "password": "testpass123"
    }
    resp = client.post("/auth/login", json=login_data)
    assert resp.status_code == 200
    tokens = resp.json()
    assert "access_token" in tokens and "refresh_token" in tokens

    # Refresh
    resp = client.post("/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert resp.status_code == 200
    assert "access_token" in resp.json()

    # Logout
    resp = client.post("/auth/logout", json={"refresh_token": tokens["refresh_token"]})
    assert resp.status_code == 200
    assert "detail" in resp.json()