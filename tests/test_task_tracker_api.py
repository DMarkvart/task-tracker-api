import pytest

from main import app
from fastapi.testclient import TestClient
from services import tasks_services

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_tasks() -> None:
    tasks_services._tasks.clear()
    tasks_services._task_id = 1


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task() -> None:
    response = client.post("/tasks", json={"title": "Buy milk", "priority": 5})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Buy milk"
    assert data["priority"] == 5
    assert data["status"] == "todo"


def test_create_task_empty_title() -> None:
    response = client.post("/tasks", json={"title": "", "priority": 5})
    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_invalid_priority() -> None:
    response = client.post("/tasks", json={"title": "Buy milk", "priority": 55})
    assert response.status_code == 422
    assert "detail" in response.json()



def test_get_all_task() -> None:
    client.post("/tasks", json={"title": "Buy milk", "priority": 5})
    client.post("/tasks", json={"title": "Buy bread", "priority": 5})

    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_task_by_id() -> None:
    client.post("/tasks", json={"title": "Buy milk", "priority": 5})
    client.post("/tasks", json={"title": "Buy bread", "priority": 5})

    response = client.get("/tasks/1")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Buy milk"
    assert data["priority"] == 5


def test_get_stats()-> None:
    client.post("/tasks", json={"title": "By milk", "priority": 5})
    client.post("/tasks", json={"title": "By bread", "priority": 5})

    response = client.get("/tasks/stats")
    assert response.status_code == 200

    data = response.json()

    assert data["todo"] == 2
    assert data["total"] == 2
    assert data["done"] == 0
