from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to fastapi",
        "status": "Updated successfully",
        "deployment": "Automatic deployment"
    }

def test_employees():
    response = client.get("/employees")
     
    assert response.status_code == 200