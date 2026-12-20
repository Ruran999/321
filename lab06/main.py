"""ЛР 6, вариант 4: библиотека."""
from pathlib import Path
from datetime import date
from collections import Counter


def read_books(path):
    books = []
    errors = []
    with path.open(encoding="utf-8-sig") as file:
        for i, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                author, title, raw_year = map(str.strip, line.split(";"))
                year = int(raw_year)
                if not author or not title or not 1 <= year <= date.today().year:
                    raise ValueError("Недопустимые поля")
                books.append((author, title, year))
            except ValueError:
                errors.append(i)
    return books, errors


def summarize(books, author):
    found = [b for b in books if b[0].casefold() == author.casefold()]
    oldest = min(books, key=lambda b: b[2], default=None)
    decades = Counter(b[2] // 10 * 10 for b in books)
    return found, oldest, dict(sorted(decades.items()))


def main():
    name = input("Файл (Enter — books.csv): ").strip()
    path = Path(name) if name else Path(__file__).with_name("books.csv")
    try:
        books, errors = read_books(path)
    except (OSError, UnicodeError) as exc:
        print("Ошибка файла:", exc)
        return
    for i in errors:
        print(f"Пропущена строка {i}")
    if not books:
        print("Нет корректных записей.")
        return
    author = input("Автор: ").strip()
    if not author:
        print("Ошибка: пустое имя автора")
        return
    found, oldest, decades = summarize(books, author)
    print("Книги автора:")
    for a, title, year in found:
        print(f"{a}; {title}; {year}")
    if not found:
        print("Не найдено")
    print("Старейшая:", *oldest, sep=" | ")
    print("По десятилетиям:")
    for decade, count in decades.items():
        print(f"{decade}-е: {count}")


if __name__ == "__main__":
    main()
