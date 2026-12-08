import logging
from typing import Dict, List, Optional

logger = logging.getLogger("devops-api.service")


class TaskService:
    def __init__(self) -> None:
        self._tasks: Dict[int, dict] = {}
        self._next_id: int = 1

    def list_tasks(self) -> List[dict]:
        logger.info("Listando %d tarefas", len(self._tasks))
        return list(self._tasks.values())

    def create_task(self, title: str, priority: str = "medium") -> dict:
        clean_title = title.strip()
        if not clean_title:
            logger.warning("Tentativa de criar tarefa com título vazio")
            raise ValueError("Title must not be empty")

        allowed_priorities = {"low", "medium", "high"}
        if priority not in allowed_priorities:
            logger.warning("Prioridade inválida recebida: %s", priority)
            raise ValueError("Priority must be low, medium, or high")

        task = {
            "id": self._next_id,
            "title": clean_title,
            "priority": priority,
            "completed": False,
        }
        self._tasks[self._next_id] = task
        self._next_id += 1
        logger.info("Tarefa criada com id=%d e prioridade=%s", task["id"], priority)
        return task

    def complete_task(self, task_id: int) -> Optional[dict]:
        task = self._tasks.get(task_id)
        if not task:
            logger.warning("Tarefa id=%d não encontrada para concluir", task_id)
            return None
        task["completed"] = True
        logger.info("Tarefa id=%d marcada como concluída", task_id)
        return task

    def delete_task(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            logger.warning("Tarefa id=%d não encontrada para remoção", task_id)
            return False
        del self._tasks[task_id]
        logger.info("Tarefa id=%d removida", task_id)
        return True