# main.py
from models.user import User
from models.project import Project
from models.task import Task
from services.user_service import add_user, show_all_users, find_user_by_id
from services.project_service import add_project, show_all_projects, find_project_by_id
from services.task_service import add_task, show_all_tasks, find_task_by_id
from storage import load_users, save_users, load_projects, save_projects, load_tasks, save_tasks
from utils import input_int, input_str, input_choice

def create_new_task(
    tasks: list[Task], 
    projects: list[Project], 
    users: list[User]
) -> None:
    """Сценарий создания новой задачи."""
    if not projects:
        print("Сначала создайте хотя бы один проект.")
        return
    if not users:
        print("Сначала добавьте хотя бы одного пользователя.")
        return

    show_all_projects(projects)
    project_id = input_int("Введите ID проекта для задачи: ")
    project = find_project_by_id(projects, project_id)
    
    if not project:
        print("Проект с таким ID не найден.")
        return

    show_all_users(users)
    user_id = input_int("Введите ID исполнителя: ")
    user = find_user_by_id(users, user_id)
    
    if not user:
        print("Пользователь с таким ID не найден.")
        return

    title = input_str("Введите название задачи: ")
    new_task = add_task(tasks, title, project, user)
    print(f"Задача '{new_task.title}' успешно создана!")

def main() -> None:
    """Главная функция приложения."""
    # Загрузка данных
    users = load_users()
    projects = load_projects()
    tasks = load_tasks(tasks=[], projects=projects, users=users)

    while True:
        print("\n=== Менеджер Проектов ===")
        print("1. Показать проекты")
        print("2. Добавить проект")
        print("3. Показать пользователей")
        print("4. Добавить пользователя")
        print("5. Показать задачи")
        print("6. Создать задачу")
        print("0. Выход")

        choice = input_choice("Выберите действие: ", ["0", "1", "2", "3", "4", "5", "6"])

        if choice == "1":
            show_all_projects(projects)
        elif choice == "2":
            title = input_str("Название проекта: ")
            desc = input_str("Описание (или нажмите Enter): ")
            add_project(projects, title, desc)
            print("Проект добавлен.")
        elif choice == "3":
            show_all_users(users)
        elif choice == "4":
            name = input_str("Имя пользователя: ")
            email = input_str("Email: ")
            add_user(users, name, email)
            print("Пользователь добавлен.")
        elif choice == "5":
            show_all_tasks(tasks)
        elif choice == "6":
            create_new_task(tasks, projects, users)
        elif choice == "0":
            # Сохранение данных перед выходом
            save_users(users)
            save_projects(projects)
            save_tasks(tasks)
            print("Данные сохранены. До свидания!")
            break

if __name__ == "__main__":
    main()