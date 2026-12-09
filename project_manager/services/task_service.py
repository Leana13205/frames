# services/task_service.py
from typing import List, Optional
from models.task import Task
from models.project import Project
from models.user import User


def add_task(
    tasks: List[Task],
    title: str,
    project: Project,
    assignee: User,
    status: str = "todo"
) -> Task:
    """Создает новую задачу и добавляет её в список."""
    new_id = max([t.id for t in tasks], default=0) + 1
    new_task = Task(new_id, title, project, assignee, status)
    tasks.append(new_task)
    return new_task


def find_task_by_id(tasks: List[Task], task_id: int) -> Optional[Task]:
    """Ищет задачу по ID."""
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def show_all_tasks(tasks: List[Task]) -> None:
    """Выводит список всех задач."""
    if not tasks:
        print("Список задач пуст.")
        return
    print("\n--- Список задач ---")
    for task in tasks:
        print(task)
        print("-" * 20)
    print("------------------\n")
