"""ЛР 9, вариант 4: полиморфные публикации."""
from abc import ABC, abstractmethod
from datetime import date


class Publication(ABC):
    def __init__(self, title, year):
        if not title.strip() or type(year) is not int or not 1 <= year <= date.today().year:
            raise ValueError("Недопустимое название или год")
        self.title = title.strip()
        self.year = year

    @abstractmethod
    def describe(self):
        pass


class Book(Publication):
    def __init__(self, title, year, author):
        super().__init__(title, year)
        if not author.strip():
            raise ValueError("Пустой автор")
        self.author = author.strip()

    def describe(self):
        return f"Книга: {self.author}. {self.title}. — {self.year}."


class Magazine(Publication):
    def __init__(self, title, year, issue):
        super().__init__(title, year)
        if type(issue) is not int or issue < 1:
            raise ValueError("Номер выпуска должен быть положительным")
        self.issue = issue

    def describe(self):
        return f"Журнал: {self.title}. — {self.year}. — № {self.issue}."


class Article(Publication):
    def __init__(self, title, year, author, journal):
        super().__init__(title, year)
        if not author.strip() or not journal.strip():
            raise ValueError("Автор и журнал обязательны")
        self.author, self.journal = author.strip(), journal.strip()

    def describe(self):
        return f"Статья: {self.author}. {self.title} // {self.journal}. — {self.year}."


def read_publication():
    kind = input("1 — книга, 2 — журнал, 3 — статья: ")
    if kind not in ("1", "2", "3"):
        raise ValueError("Неизвестный тип")
    title = input("Название: ")
    year = int(input("Год: "))
    if kind == "1":
        return Book(title, year, input("Автор: "))
    if kind == "2":
        return Magazine(title, year, int(input("Номер выпуска: ")))
    return Article(title, year, input("Автор: "), input("Журнал: "))


def main():
    publications: list[Publication] = []
    while True:
        command = input("1 — добавить, 2 — отчёт, 0 — выход: ")
        if command == "0":
            break
        if command == "1":
            try:
                publications.append(read_publication())
            except ValueError as exc:
                print("Ошибка:", exc)
        elif command == "2":
            for p in publications:
                print(p.describe())  # Один вызов для всех типов
            print("Всего:", len(publications))
            if publications:
                print("Самая ранняя:", min(publications, key=lambda p: p.year).describe())
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
