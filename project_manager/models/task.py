# models/task.py
from models.user import User
from models.project import Project
from datetime import date
from typing import Optional

class Task:
    """Класс, представляющий задачу в проекте."""

    def __init__(self, task_id: int, title: str, project: Project, assignee: User, status: str = "todo"):
        """
        Инициализирует объект Task.
        
        Args:
            task_id: Уникальный идентификатор задачи.
            title: Заголовок задачи.
            project: Объект проекта, к которому относится задача.
            assignee: Объект пользователя, назначенного исполнителем.
            status: Статус задачи (todo, in_progress, done).
        """
        self.id = task_id
        self.title = title
        self.project = project  # Ссылка на объект Project
        self.assignee = assignee  # Ссылка на объект User
        self.status = status
        self.created_at = date.today().isoformat()

    def change_status(self, new_status: str) -> bool:
        """
        Изменяет статус задачи.
        
        Args:
            new_status: Новый статус (todo, in_progress, done).
            
        Returns:
            True, если статус изменен успешно, иначе False.
        """
        valid_statuses = ["todo", "in_progress", "done"]
        if new_status in valid_statuses:
            self.status = new_status
            return True
        return False

    def reassign(self, new_assignee: User) -> None:
        """Переназначает задачу другому пользователю."""
        self.assignee = new_assignee

    def __str__(self) -> str:
        """Возвращает строковое представление задачи."""
        status_ru = {
            "todo": "К выполнению",
            "in_progress": "В работе",
            "done": "Готово"
        }.get(self.status, self.status)
        
        return (f"[{self.id}] {self.title}\n"
                f"  Проект: {self.project.title}\n"
                f"  Исполнитель: {self.assignee.name}\n"
                f"  Статус: {status_ru}")

    def to_dict(self) -> dict:
        """Преобразует объект в словарь для JSON.
        Важно: сохраняем только ID связанных объектов, а не сами объекты."""
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project.id,
            "assignee_id": self.assignee.id,
            "status": self.status,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: dict, projects: list[Project], users: list[User]) -> Optional["Task"]:
        """
        Создает объект Task из словаря, восстанавливая связи по ID.
        
        Args:
            data: Словарь с данными задачи.
            projects: Список всех объектов проектов (для поиска по ID).
            users: Список всех объектов пользователей (для поиска по ID).
            
        Returns:
            Объект Task или None, если связанные объекты не найдены.
        """
        # Находим объекты Project и User по их ID
        project = next((p for p in projects if p.id == data["project_id"]), None)
        user = next((u for u in users if u.id == data["assignee_id"]), None)

        if project and user:
            task = cls(
                task_id=data["id"],
                title=data["title"],
                project=project,
                assignee=user,
                status=data.get("status", "todo")
            )
            task.created_at = data.get("created_at", date.today().isoformat())
            return task
        return None