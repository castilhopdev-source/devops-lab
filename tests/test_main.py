from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "DevOps Lab funcionando!"}

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "hostname" in data
    assert "environment" in data
    assert "database" in data

def test_info():
    response = client.get("/info")
    assert response.status_code == 200
    data = response.json()
    assert data["app"] == "devops-lab"
    assert data["version"] == "1.0.0"