# tests/test_user.py
from models.user import User


def test_user_creation():
    """Проверка создания объекта User."""
    user = User(1, "Иван Иванов", "ivan@example.com")
    assert user.id == 1
    assert user.name == "Иван Иванов"
    assert user.email == "ivan@example.com"


def test_user_str():
    """Проверка строкового представления."""
    user = User(1, "Иван Иванов", "ivan@example.com")
    assert str(user) == "[1] Иван Иванов (ivan@example.com)"


def test_user_to_dict():
    """Проверка преобразования в словарь."""
    user = User(1, "Иван Иванов", "ivan@example.com")
    data = user.to_dict()
    assert data["id"] == 1
    assert data["name"] == "Иван Иванов"
