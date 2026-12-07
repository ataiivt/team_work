class Book:
    def __init__(self, book_id, title, author, year):
        if not isinstance(book_id, int) or book_id <= 0:
            raise ValueError("ID книги должен быть положительным числом")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название книги не может быть пустым")

        if not isinstance(author, str) or not author.strip():
            raise ValueError("Имя автора не может быть пустым")

        if not isinstance(year, int) or year <= 0:
            raise ValueError("Некорректный год издания")

        self.book_id = book_id
        self.title = title.strip()
        self.author = author.strip()
        self.year = year
        self.is_available = True

    def __str__(self):
        status = "Доступна" if self.is_available else "Выдана"
        return (
            f"ID: {self.book_id} | "
            f"{self.title} | {self.author} | "
            f"{self.year} | {status}"
        )