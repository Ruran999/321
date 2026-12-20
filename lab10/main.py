"""ЛР 10, вариант 4: журнал оценок с JSON-хранилищем."""
import json
from pathlib import Path


class JournalError(Exception):
    """Ошибка предметной области."""


class Student:
    def __init__(self, name, grades=None):
        if not isinstance(name, str) or not name.strip():
            raise JournalError("Имя не может быть пустым")
        self.name = name.strip()
        self.grades = []
        if grades is not None:
            if not isinstance(grades, list):
                raise JournalError("Оценки должны быть списком")
            for grade in grades:
                self.add_grade(grade)

    def add_grade(self, grade):
        if type(grade) is not int or not 2 <= grade <= 5:
            raise JournalError("Оценка должна быть целым числом от 2 до 5")
        self.grades.append(grade)

    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else None


class Journal:
    def __init__(self):
        self.students = {}

    def add(self, name, grades=None):
        student = Student(name, grades)
        key = student.name.casefold()
        if key in self.students:
            raise JournalError("Студент уже существует")
        self.students[key] = student

    def get(self, name):
        key = name.strip().casefold()
        if key not in self.students:
            raise JournalError("Студент не найден")
        return self.students[key]

    def remove(self, name):
        student = self.get(name)
        del self.students[student.name.casefold()]

    def average(self):
        grades = [g for s in self.students.values() for g in s.grades]
        return sum(grades) / len(grades) if grades else None


def load(path):
    journal = Journal()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return journal
    if not isinstance(data, list):
        raise ValueError("Ожидается список студентов")
    for record in data:
        if not isinstance(record, dict) or set(record) != {"name", "grades"} or not isinstance(record["grades"], list):
            raise ValueError("Неверный формат записи")
        try:
            journal.add(record["name"], record["grades"])
        except JournalError as exc:
            raise ValueError(str(exc)) from exc
    return journal


def save(path, journal):
    data = [{"name": s.name, "grades": s.grades} for s in journal.students.values()]
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def format_average(value):
    return "нет оценок" if value is None else f"{value:.2f}"


def print_report(journal):
    for student in journal.students.values():
        print(f"{student.name}: {student.grades}; среднее: {format_average(student.average())}")
    print("Среднее по всем оценкам:", format_average(journal.average()))


def main(path=None):
    if path is None:
        path = Path(__file__).with_name("journal.json")
    try:
        journal = load(path)
    except (ValueError, UnicodeError) as exc:
        print("Ошибка формата файла:", exc)
        return
    except OSError as exc:
        print("Ошибка чтения файла:", exc)
        return
    while True:
        cmd = input("1 — добавить студента, 2 — удалить, 3 — оценка, 4 — отчёт, 5 — удалить оценку, 0 — выход: ")
        try:
            if cmd == "0":
                try:
                    save(path, journal)
                except OSError as exc:
                    print("Ошибка сохранения:", exc)
                    continue
                print("Данные сохранены.")
                break
            if cmd == "1":
                journal.add(input("Имя: "))
            elif cmd == "2":
                journal.remove(input("Имя: "))
            elif cmd == "3":
                journal.get(input("Имя: ")).add_grade(int(input("Оценка: ")))
            elif cmd == "4":
                print_report(journal)
            elif cmd == "5":
                student = journal.get(input("Имя: "))
                print("Оценки:", student.grades)
                number = int(input("Номер оценки (с 1): "))
                if not 1 <= number <= len(student.grades):
                    raise JournalError("Неверный номер оценки")
                student.grades.pop(number - 1)
            else:
                print("Неизвестная команда.")
        except JournalError as exc:
            print("Ошибка операции:", exc)
        except ValueError:
            print("Ошибка ввода: требуется целое число")


if __name__ == "__main__":
    main()
