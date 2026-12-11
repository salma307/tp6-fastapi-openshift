from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_message():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "the server is now active"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_medicine():
    response = client.get("/medicine")
    assert response.status_code == 200
    assert len(response.json()["medicines"]) == 3
