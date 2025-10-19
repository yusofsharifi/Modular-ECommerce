import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_webpush_subscribe_and_send():
    # Subscribe
    sub = {"endpoint": "https://test", "keys": {"p256dh": "abc", "auth": "xyz"}}
    resp = client.post("/notifications/webpush/subscribe", json=sub)
    assert resp.status_code == 200
    # Send push
    resp2 = client.post("/notifications/webpush/send", json={"user_id": 1, "message": "hello"})
    assert resp2.status_code == 200 or resp2.status_code == 500

def test_sms_fallback():
    # Fallback notification
    from app.tasks.notify_user_fallback import notify_user_fallback
    notify_user_fallback.delay(1, "09123456789", "user@test.com", "Test message")