# main.py (версия ПР1)
project_name = "Разработка сайта"
task_title = "Сверстать главную страницу"
is_done = False

def get_task_status(is_completed):
    if is_completed:
        return "Задача выполнена"
    return "Задача в работе"

print(f"Проект: {project_name}")
print(f"Задача: {task_title}")
print(get_task_status(is_done))