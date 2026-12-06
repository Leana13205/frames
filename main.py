import datetime

# Данные книги
book_title = "Мастер и Маргарита"
book_author = "Михаил Булгаков"
book_id = 101
is_available = True  # Статус книги

# Данные читателя
reader_name = "Иван Петров"
reader_ticket = "B-12345"

# Дата
today = datetime.date.today()
return_date = today + datetime.timedelta(days=14)

def get_book_status(is_avail: bool) -> str:
    """Проверка статуса."""
    if is_avail:
        return "Книга доступна"
    else:
        return "Книга выдана"

def issue_book(title: str, reader: str, date: datetime.date) -> str:
    """Оформление выдачи."""