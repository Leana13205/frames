# utils.py
from typing import Optional


def input_int(prompt: str) -> int:
    """Запрашивает у пользователя целое число."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Ошибка: введите целое число.")


def input_str(prompt: str) -> str:
    """Запрашивает у пользователя строку."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: ввод не может быть пустым.")


def input_choice(prompt: str, choices: list[str]) -> str:
    """Запрашивает выбор из списка допустимых значений."""
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        print(f"Ошибка: выберите один из вариантов: {', '.join(choices)}")