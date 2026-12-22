from fastapi.testclient import TestClient
from main import app

client = TestClient()

def test_home():
    response = client.get("/")
    assert response.status_code == 20
    assert response.json() == {
        "message": "Welcome to FastAPI"
    }

def test_employees():
    response = client.get("/employees")
    assert response.status_Code == 200