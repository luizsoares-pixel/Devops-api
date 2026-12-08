from fastapi.testclient import TestClient
from app.main import app, service

client = TestClient(app)


def setup_function():
    service._items.clear()
    service._next_id = 1


def test_health_endpoint_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_task_returns_201():
    response = client.post("/tasks", json={"title": "Configurar pipeline CI"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Configurar pipeline CI"}


def test_list_tasks_returns_created_items():
    client.post("/tasks", json={"title": "Tarefa 1"})
    client.post("/tasks", json={"title": "Tarefa 2"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_empty_title_returns_400():
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 400


def test_delete_missing_task_returns_404():
    response = client.delete("/tasks/999")
    assert response.status_code == 404