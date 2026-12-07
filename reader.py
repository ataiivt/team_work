class Reader:
    def __init__(self, reader_id, name):
        if not isinstance(reader_id, int) or reader_id <= 0:
            raise ValueError("ID читателя должен быть положительным")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя читателя не может быть пустым")

        self.reader_id = reader_id
        self.name = name.strip()
        self.borrowed_books = []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
            return True
        return False

    def __str__(self):
        return (
            f"ID: {self.reader_id} | "
            f"Имя: {self.name} | "
            f"Книг на руках: {len(self.borrowed_books)}"
        )