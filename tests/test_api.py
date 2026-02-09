from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)


def test_predict_endpoint():
    response = client.post(
        "/predict",
        json={"f1": 0.5, "f2": -1.2, "f3": 0.3},
    )
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "confidence" in data
    assert "latency_ms" in data


def test_metrics_endpoint():
    response = client.get("/metrics/latest")
    assert response.status_code == 200
