import logging
import os
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from app.tasks_service import TaskService

log_level = os.getenv("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
    level=getattr(logging, log_level, logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("devops-api.main")

app = FastAPI(
    title=os.getenv("APP_NAME", "DevOps Tasks API"),
    version=os.getenv("APP_VERSION", "1.0.0"),
)
service = TaskService()


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    priority: str = Field(default="medium")


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check() -> dict:
    logger.debug("Health check consultado")
    return {
        "status": "UP",
        "service": os.getenv("APP_NAME", "DevOps Tasks API"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
    }


@app.get("/tasks", status_code=status.HTTP_200_OK)
def get_tasks() -> list[dict]:
    return service.list_tasks()


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def post_task(payload: TaskCreate) -> dict:
    try:
        return service.create_task(title=payload.title, priority=payload.priority)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@app.patch("/tasks/{task_id}/complete", status_code=status.HTTP_200_OK)
def patch_complete_task(task_id: int) -> dict:
    task = service.complete_task(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_task(task_id: int) -> None:
    deleted = service.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")