# services/project_service.py
from typing import List, Optional
from models.project import Project


def add_project(
    projects: List[Project],
    title: str,
    description: str = ""
) -> Project:
    """Добавляет новый проект в список."""
    new_id = max([p.id for p in projects], default=0) + 1
    new_project = Project(new_id, title, description)
    projects.append(new_project)
    return new_project


def find_project_by_id(
    projects: List[Project],
    project_id: int
) -> Optional[Project]:
    """Ищет проект по ID."""
    for project in projects:
        if project.id == project_id:
            return project
    return None


def show_all_projects(projects: List[Project]) -> None:
    """Выводит список всех проектов."""
    if not projects:
        print("Список проектов пуст.")
        return
    print("\n--- Список проектов ---")
    for project in projects:
        print(project)
    print("---------------------\n")
