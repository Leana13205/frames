# models/user.py
from typing import Optional

class User:
    """Класс, представляющий пользователя (исполнителя) в системе."""

    def __init__(self, user_id: int, name: str, email: str):
        """
        Инициализирует объект User.
        
        Args:
            user_id: Уникальный идентификатор пользователя.
            name: Имя пользователя.
            email: Электронная почта.
        """
        self.id = user_id
        self.name = name
        self.email = email

    def __str__(self) -> str:
        """Возвращает строковое представление пользователя."""
        return f"[{self.id}] {self.name} ({self.email})"

    def to_dict(self) -> dict:
        """Преобразует объект в словарь для сохранения в JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """
        Создает объект User из словаря (при загрузке из JSON).
        
        Args:
            data: Словарь с данными пользователя.
            
        Returns:
            Объект класса User.
        """
        return cls(
            user_id=data["id"],
            name=data["name"],
            email=data["email"]
        )