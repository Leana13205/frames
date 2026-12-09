# storage.py
import json
import os
from typing import List
from models.user import User
from models.project import Project
from models.task import Task

DATA_DIR = "data"

def _ensure_dir_exists() -> None:
    """Убеждается, что папка data существует."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_users(filename: str = "users.json") -> List[User]:
    """Загружает пользователей из JSON и создает объекты User."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    users = []
    for item in data:
        user = User.from_dict(item)
        users.append(user)
    return users

def save_users(users: List[User], filename: str = "users.json") -> None:
    """Сохраняет список объектов User в JSON."""
    _ensure_dir_exists()
    filepath = os.path.join(DATA_DIR, filename)
    
    # Превращаем объекты в словари перед сохранением
    data = [user.to_dict() for user in users]
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_projects(filename: str = "projects.json") -> List[Project]:
    """Загружает проекты из JSON и создает объекты Project."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    projects = []
    for item in data:
        project = Project.from_dict(item)
        projects.append(project)
    return projects

def save_projects(projects: List[Project], filename: str = "projects.json") -> None:
    """Сохраняет список объектов Project в JSON."""
    _ensure_dir_exists()
    filepath = os.path.join(DATA_DIR, filename)
    
    data = [project.to_dict() for project in projects]
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_tasks(
    filename: str = "tasks.json", 
    projects: List[Project] = None, 
    users: List[User] = None
) -> List[Task]:
    """
    Загружает задачи из JSON. 
    ВАЖНО: Для восстановления связей нужны списки проектов и пользователей.
    """
    if projects is None:
        projects = []
    if users is None:
        users = []

    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    tasks = []
    for item in data:
        # Используем метод from_dict класса Task, который сам найдет связанные объекты
        task = Task.from_dict(item, projects, users)
        if task:
            tasks.append(task)
    return tasks

def save_tasks(tasks: List[Task], filename: str = "tasks.json") -> None:
    """Сохраняет список объектов Task в JSON."""
    _ensure_dir_exists()
    filepath = os.path.join(DATA_DIR, filename)
    
    # Превращаем объекты в словари
    data = [task.to_dict() for task in tasks]
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)