import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_payment_create_and_webhook():
    # Mock payment create
    resp = client.post("/payments/gateway/create", json={"order_id": 1, "gateway": "zarinpal"})
    assert resp.status_code == 200
    payment_url = resp.json()["payment_url"]
    # Mock webhook callback
    webhook_resp = client.post("/payments/gateway/webhook/zarinpal", json={"payment_id": 1, "Status": "OK", "Authority": "test"})
    assert webhook_resp.status_code == 200
    assert "status" in webhook_resp.json()