# models/project.py


class Project:
    """Класс, представляющий проект в системе."""

    def __init__(self, project_id: int, title: str, description: str = ""):
        """
        Инициализирует объект Project.
        
        Args:
            project_id: Уникальный идентификатор проекта.
            title: Название проекта.
            description: Описание проекта (по умолчанию пустая строка).
        """
        self.id = project_id
        self.title = title
        self.description = description

    def __str__(self) -> str:
        """Возвращает строковое представление проекта."""
        return f"[{self.id}] {self.title}"

    def to_dict(self) -> dict:
        """Преобразует объект в словарь для сохранения в JSON."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        """
        Создает объект Project из словаря (при загрузке из JSON).
        
        Args:
            data: Словарь с данными проекта.
            
        Returns:
            Объект класса Project.
        """
        return cls(
            project_id=data["id"],
            title=data["title"],
            description=data.get("description", "")
        )