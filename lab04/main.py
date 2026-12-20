"""ЛР 4, вариант 4: статистика массива."""
import math


def read_array():
    n = int(input("Размер массива: "))
    if n < 1:
        raise ValueError("Размер должен быть положительным")
    values = list(map(float, input("Числа через пробел: ").split()))
    if len(values) != n or not all(math.isfinite(x) for x in values):
        raise ValueError("Ожидается N конечных чисел")
    return values


def average(values):
    if not values:
        raise ValueError("Пустой массив")
    return sum(x / len(values) for x in values)


def min_max(values):
    if not values:
        raise ValueError("Пустой массив")
    low = high = values[0]
    for x in values[1:]:
        if x < low:
            low = x
        if x > high:
            high = x
    return low, high


def print_report(mean, low, high):
    print(f"Среднее: {mean:.6g}")
    print(f"Минимум: {low:.6g}")
    print(f"Максимум: {high:.6g}")


def main():
    try:
        values = read_array()
        mean = average(values)
        low, high = min_max(values)
        print_report(mean, low, high)
    except ValueError as exc:
        print("Ошибка:", exc)


if __name__ == "__main__":
    main()
