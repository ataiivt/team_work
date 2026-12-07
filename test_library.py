import pytest

from book import Book
from reader import Reader
from library_service import Library


def test_create_book():
    book = Book(1, "Python", "Иванов", 2024)

    assert book.title == "Python"
    assert book.author == "Иванов"
    assert book.is_available is True


def test_invalid_book():
    with pytest.raises(ValueError):
        Book(1, "", "Иванов", 2024)


def test_create_reader():
    reader = Reader(1, "Асан")

    assert reader.name == "Асан"
    assert reader.borrowed_books == []


def test_add_book():
    library = Library()

    book = library.add_book("Python", "Иванов", 2024)

    assert len(library.books) == 1
    assert book.title == "Python"


def test_find_book():
    library = Library()
    library.add_book("Python", "Иванов", 2024)

    result = library.find_book("Python")

    assert len(result) == 1


def test_remove_book():
    library = Library()
    book = library.add_book("Python", "Иванов", 2024)

    assert library.remove_book(book.book_id)
    assert len(library.books) == 0


def test_register_reader():
    library = Library()

    reader = library.register_reader("Асан")

    assert len(library.readers) == 1
    assert reader.name == "Асан"


def test_borrow_book():
    library = Library()

    book = library.add_book("Python", "Иванов", 2024)
    reader = library.register_reader("Асан")

    library.borrow_book(book.book_id, reader.reader_id)

    assert book.is_available is False
    assert book.book_id in reader.borrowed_books


def test_return_book():
    library = Library()

    book = library.add_book("Python", "Иванов", 2024)
    reader = library.register_reader("Асан")

    library.borrow_book(book.book_id, reader.reader_id)
    library.return_book(book.book_id, reader.reader_id)

    assert book.is_available is True
    assert reader.borrowed_books == []


def test_borrow_unavailable_book():
    library = Library()

    book = library.add_book("Python", "Иванов", 2024)
    reader1 = library.register_reader("Асан")
    reader2 = library.register_reader("Айжан")

    library.borrow_book(book.book_id, reader1.reader_id)

    with pytest.raises(ValueError):
        library.borrow_book(book.book_id, reader2.reader_id)


def test_get_statistics():
    library = Library()

    library.add_book("Python", "Иванов", 2024)
    library.register_reader("Асан")

    stats = library.get_statistics()

    assert stats["Всего книг"] == 1
    assert stats["Доступно книг"] == 1
    assert stats["Всего читателей"] == 1