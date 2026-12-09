# tests/test_task.py
from models.user import User
from models.project import Project
from models.task import Task

def test_task_creation():
    """Проверка создания задачи и связей."""
    user = User(1, "Иван", "ivan@test.com")
    project = Project(1, "Проект А")
    task = Task(1, "Задача 1", project, user)
    
    assert task.id == 1
    assert task.title == "Задача 1"
    assert task.project is project  # Проверка ссылки на объект
    assert task.assignee is user    # Проверка ссылки на объект
    assert task.status == "todo"

def test_task_change_status():
    """Проверка смены статуса."""
    user = User(1, "Иван", "ivan@test.com")
    project = Project(1, "Проект А")
    task = Task(1, "Задача 1", project, user)
    
    assert task.change_status("in_progress") is True
    assert task.status == "in_progress"
    
    assert task.change_status("invalid") is False  # Неверный статус

def test_task_reassign():
    """Проверка переназначения задачи."""
    user1 = User(1, "Иван", "ivan@test.com")
    user2 = User(2, "Петр", "petr@test.com")
    project = Project(1, "Проект А")
    task = Task(1, "Задача 1", project, user1)
    
    task.reassign(user2)
    assert task.assignee is user2