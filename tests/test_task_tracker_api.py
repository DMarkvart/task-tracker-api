from main import app
from fastapi import FastAPI
from fastapi.testclient import TestClient

client = TestClient(app)

def setup_function():
    pass


def test_health()->None:

    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}