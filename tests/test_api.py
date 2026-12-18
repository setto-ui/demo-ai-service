from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_predict_ok():
    r = client.post("/predict", json={"text": "xin chao"})
    assert r.status_code == 200
    assert {"label", "score"} <= r.json().keys()


def test_predict_missing_field():
    r = client.post("/predict", json={})
    assert r.status_code == 422


def test_metrics_exposed():
    assert client.get("/metrics").status_code == 200
