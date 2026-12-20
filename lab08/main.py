"""ЛР 8, вариант 4: класс Book."""
from datetime import date


class Book:
    def __init__(self, author, title, year):
        if not author.strip() or not title.strip():
            raise ValueError("Автор и название обязательны")
        if type(year) is not int or not 1 <= year <= date.today().year:
            raise ValueError("Недопустимый год")
        self.author = author.strip()
        self.title = title.strip()
        self.year = year
        self._issued = False

    @property
    def issued(self):
        return self._issued

    def issue(self):
        if self._issued:
            raise ValueError("Книга уже выдана")
        self._issued = True

    def return_book(self):
        if not self._issued:
            raise ValueError("Книга не была выдана")
        self._issued = False

    def describe(self):
        status = "выдана" if self.issued else "в наличии"
        return f"{self.author}. {self.title} ({self.year}) — {status}"


def main():
    books = []
    while len(books) < 3:
        try:
            a, t, y = input("Автор;название;год: ").split(";")
            books.append(Book(a, t, int(y)))
        except ValueError as exc:
            print("Ошибка:", exc)
    while True:
        command = input("1 — выдать, 2 — вернуть, 3 — список, 0 — выход: ")
        if command == "0":
            break
        if command == "3":
            for i, book in enumerate(books, 1):
                print(f"{i}. {book.describe()}")
            print("Выдано:", sum(b.issued for b in books), "из", len(books))
        elif command in ("1", "2"):
            try:
                number = int(input("Номер книги: "))
                if not 1 <= number <= len(books):
                    raise ValueError("Неверный номер книги")
                book = books[number - 1]
                if command == "1":
                    book.issue()
                else:
                    book.return_book()
                print(book.describe())
            except ValueError as exc:
                print("Ошибка:", exc)
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
