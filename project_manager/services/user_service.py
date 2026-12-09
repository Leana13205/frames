# services/user_service.py
from typing import List, Optional
from models.user import User


def add_user(users: List[User], name: str, email: str) -> User:
    """Добавляет нового пользователя в список и возвращает созданный объект."""
    new_id = max([u.id for u in users], default=0) + 1
    new_user = User(new_id, name, email)
    users.append(new_user)
    return new_user


def find_user_by_id(users: List[User], user_id: int) -> Optional[User]:
    """Ищет пользователя по ID."""
    for user in users:
        if user.id == user_id:
            return user
    return None


def show_all_users(users: List[User]) -> None:
    """Выводит список всех пользователей."""
    if not users:
        print("Список пользователей пуст.")
        return
    print("\n--- Список пользователей ---")
    for user in users:
        print(user)
    print("--------------------------\n")
