import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_trigger_backup_and_list():
    resp = client.post("/admin/backup/trigger")
    assert resp.status_code == 200
    resp2 = client.get("/admin/backup/list")
    assert resp2.status_code == 200
    assert isinstance(resp2.json(), list)