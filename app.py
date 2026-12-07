
from library_service import Library


def main():
    library = Library()

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Найти книгу")
        print("4. Удалить книгу")
        print("5. Зарегистрировать читателя")
        print("6. Показать читателей")
        print("7. Выдать книгу")
        print("8. Вернуть книгу")
        print("9. Показать задолженности")
        print("10. Статистика библиотеки")
        print("0. Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == "1":
                title = input("Название книги: ")
                author = input("Автор: ")
                year = int(input("Год издания: "))

                book = library.add_book(title, author, year)
                print("Книга успешно добавлена!")
                print(book)

            elif choice == "2":
                books = library.show_books()

                if not books:
                    print("Библиотека пуста.")
                else:
                    for book in books:
                        print(book)

            elif choice == "3":
                keyword = input("Введите название или автора: ")
                results = library.find_book(keyword)

                if results:
                    for book in results:
                        print(book)
                else:
                    print("Книги не найдены.")

            elif choice == "4":
                book_id = int(input("Введите ID книги: "))

                if library.remove_book(book_id):
                    print("Книга удалена.")
                else:
                    print("Книга не найдена.")

            elif choice == "5":
                name = input("Имя читателя: ")
                reader = library.register_reader(name)

                print("Читатель зарегистрирован!")
                print(reader)

            elif choice == "6":
                if not library.readers:
                    print("Читателей пока нет.")
                else:
                    for reader in library.readers:
                        print(reader)

            elif choice == "7":
                book_id = int(input("ID книги: "))
                reader_id = int(input("ID читателя: "))

                library.borrow_book(book_id, reader_id)
                print("Книга успешно выдана!")

            elif choice == "8":
                book_id = int(input("ID книги: "))
                reader_id = int(input("ID читателя: "))

                library.return_book(book_id, reader_id)
                print("Книга успешно возвращена!")

            elif choice == "9":
                debtors = library.get_debtors()

                if debtors:
                    print("Читатели с книгами на руках:")
                    for reader in debtors:
                        print(reader)
                else:
                    print("Выданных книг нет.")

            elif choice == "10":
                statistics = library.get_statistics()

                print("\nСтатистика библиотеки:")
                for key, value in statistics.items():
                    print(f"{key}: {value}")

            elif choice == "0":
                print("Завершение программы.")
                break

            else:
                print("Неверный выбор.")

        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
