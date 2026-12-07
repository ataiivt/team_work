
from book import Book
from reader import Reader


class Library:
    def __init__(self):
        self.books = []
        self.readers = []
        self.borrow_records = {}

    def add_book(self, title, author, year):
        book_id = max(
            (book.book_id for book in self.books),
            default=0
        ) + 1

        book = Book(book_id, title, author, year)
        self.books.append(book)
        return book

    def show_books(self):
        return self.books

    def find_book(self, keyword):
        if not isinstance(keyword, str):
            raise ValueError("Поисковый запрос должен быть текстом")

        keyword = keyword.casefold().strip()

        return [
            book for book in self.books
            if keyword in book.title.casefold()
            or keyword in book.author.casefold()
        ]

    def remove_book(self, book_id):
        book = self.get_book(book_id)

        if book is None:
            return False

        if not book.is_available:
            raise ValueError("Нельзя удалить выданную книгу")

        self.books.remove(book)
        return True

    def register_reader(self, name):
        reader_id = max(
            (reader.reader_id for reader in self.readers),
            default=0
        ) + 1

        reader = Reader(reader_id, name)
        self.readers.append(reader)
        return reader

    def get_book(self, book_id):
        return next(
            (book for book in self.books
             if book.book_id == book_id),
            None
        )

    def get_reader(self, reader_id):
        return next(
            (reader for reader in self.readers
             if reader.reader_id == reader_id),
            None
        )

    def borrow_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)

        if book is None:
            raise ValueError("Книга не найдена")

        if reader is None:
            raise ValueError("Читатель не найден")

        if not book.is_available:
            raise ValueError("Книга уже выдана")

        book.is_available = False
        reader.borrow_book(book_id)

        self.borrow_records[book_id] = reader_id

        return True

    def return_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)

        if book is None or reader is None:
            raise ValueError("Книга или читатель не найдены")

        if self.borrow_records.get(book_id) != reader_id:
            raise ValueError("Эта книга не числится за читателем")

        reader.return_book(book_id)
        book.is_available = True

        del self.borrow_records[book_id]

        return True

    def get_debtors(self):
        return [
            reader for reader in self.readers
            if reader.borrowed_books
        ]

    def get_available_books(self):
        return [
            book for book in self.books
            if book.is_available
        ]

    def get_statistics(self):
        return {
            "Всего книг": len(self.books),
            "Доступно книг": len(self.get_available_books()),
            "Выдано книг": len(self.borrow_records),
            "Всего читателей": len(self.readers)
        }
