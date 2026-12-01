"""Basic route tests for the FastAPI Student API."""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["application"] == "Student API"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_students():
    response = client.get("/students")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert all("id" in student and "name" in student and "course" in student for student in data)

if __name__ == "__main__":
    import pytest
    raise SystemExit(pytest.main(["-v", __file__]))
