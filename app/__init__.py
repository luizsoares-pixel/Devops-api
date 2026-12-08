from fastapi.testclient import TestClient

from app.main import app, service

client = TestClient(app)


def setup_function() -> None:
    service._tasks.clear()
    service._next_id = 1


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_create_and_list_task() -> None:
    create_resp = client.post("/tasks", json={"title": "Configurar CI", "priority": "high"})
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["title"] == "Configurar CI"
    assert created["priority"] == "high"
    assert created["completed"] is False

    list_resp = client.get("/tasks")
    assert list_resp.status_code == 200
    assert len(list_resp.json()) == 1


def test_create_task_invalid_priority() -> None:
    response = client.post("/tasks", json={"title": "Teste", "priority": "urgent"})
    assert response.status_code == 400


def test_complete_task() -> None:
    created = client.post("/tasks", json={"title": "Rodar pytest"}).json()
    resp = client.patch(f"/tasks/{created['id']}/complete")
    assert resp.status_code == 200
    assert resp.json()["completed"] is True


def test_complete_nonexistent_task_returns_404() -> None:
    response = client.patch("/tasks/999/complete")
    assert response.status_code == 404


def test_delete_task() -> None:
    created = client.post("/tasks", json={"title": "Limpar cache"}).json()
    del_resp = client.delete(f"/tasks/{created['id']}")
    assert del_resp.status_code == 204
    assert client.get("/tasks").json() == []