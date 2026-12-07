
import json
from pathlib import Path

from book import Book
from reader import Reader


class Library:
    def __init__(self):
        self.books = []
        self.readers = []
        self.borrow_records = {}
        self.data_file = Path(__file__).with_name("library_data.json")
        self.load_data()

    def save_data(self):
        data = {
            "books": [
                {
                    "book_id": book.book_id,
                    "title": book.title,
                    "author": book.author,
                    "year": book.year,
                    "is_available": book.is_available
                }
                for book in self.books
            ],
            "readers": [
                {
                    "reader_id": reader.reader_id,
                    "name": reader.name,
                    "borrowed_books": reader.borrowed_books
                }
                for reader in self.readers
            ],
            "borrow_records": self.borrow_records
        }

        self.data_file.write_text(
            json.dumps(data, ensure_ascii=False, indent=4),
            encoding="utf-8"
        )

    def load_data(self):
        if not self.data_file.exists():
            self.save_data()
            return

        try:
            data = json.loads(
                self.data_file.read_text(encoding="utf-8")
            )

            self.books = []
            for item in data.get("books", []):
                book = Book(
                    item["book_id"],
                    item["title"],
                    item["author"],
                    item["year"]
                )
                book.is_available = item.get("is_available", True)
                self.books.append(book)

            self.readers = []
            for item in data.get("readers", []):
                reader = Reader(
                    item["reader_id"],
                    item["name"]
                )
                reader.borrowed_books = item.get(
                    "borrowed_books", []
                )
                self.readers.append(reader)

            self.borrow_records = {
                int(book_id): reader_id
                for book_id, reader_id
                in data.get("borrow_records", {}).items()
            }

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise ValueError(
                f"Не удалось загрузить данные библиотеки: {error}"
            ) from error

    def add_book(self, title, author, year):
        book_id = max(
            (book.book_id for book in self.books),
            default=0
        ) + 1

        book = Book(book_id, title, author, year)
        self.books.append(book)
        self.save_data()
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
        self.save_data()
        return True

    def register_reader(self, name):
        reader_id = max(
            (reader.reader_id for reader in self.readers),
            default=0
        ) + 1

        reader = Reader(reader_id, name)
        self.readers.append(reader)
        self.save_data()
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

        self.save_data()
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

        self.save_data()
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
