# tests/test_project.py
from models.project import Project


def test_project_creation():
    """Проверка создания объекта Project."""
    project = Project(1, "Разработка сайта", "Сайт для компании")
    assert project.id == 1
    assert project.title == "Разработка сайта"
    assert project.description == "Сайт для компании"


def test_project_str():
    """Проверка строкового представления."""
    project = Project(1, "Разработка сайта")
    assert str(project) == "[1] Разработка сайта"
