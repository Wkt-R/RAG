from fastapi.testclient import TestClient

from app import main
from app.main import app

client = TestClient(app)


def test_health_ok():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_health_db_unavailable(monkeypatch):
    monkeypatch.setattr(main, "check_db", lambda url: False)
    resp = client.get("/health/db")
    assert resp.status_code == 503


def test_health_db_ok(monkeypatch):
    monkeypatch.setattr(main, "check_db", lambda url: True)
    resp = client.get("/health/db")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
