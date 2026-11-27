import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

# Test the hello endpoint
def test_hello(client):
    response = client.get("/hello?name=DAndre")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Hello, DAndre!"

# Test the sum endpoint
def test_sum(client):
    response = client.post("/sum", json={"numbers": [1, 2, 3]})
    assert response.status_code == 200
    assert response.get_json()["sum"] == 6

# Test missing numbers
def test_missing_numbers(client):
    response = client.post("/sum", json={})
    assert response.status_code == 400

# Test invalid numbers
def test_invalid_numbers(client):
    response = client.post("/sum", json={"numbers": ["a", "b"]})
    assert response.status_code == 400