import pytest
from fastapi.testclient import TestClient
from analytics_service.app.main import app

client = TestClient(app)

def test_event_and_summary():
    event = {
        "session_id": "abc",
        "user_id": 1,
        "page": "/products/2",
        "action": "product_view",
        "product_id": 2,
        "device": "mobile",
        "referrer": "google.com",
        "duration": 3.2,
        "meta": {}
    }
    resp = client.post("/analytics/event", json=event)
    assert resp.status_code == 200
    resp2 = client.get("/analytics/summary")
    assert resp2.status_code == 200
    assert "total_views" in resp2.json()