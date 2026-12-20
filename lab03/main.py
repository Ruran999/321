"""ЛР 3, вариант 4: замена отрицательных элементов."""
import math


def replace_negative(numbers):
    count = 0
    for i in range(len(numbers)):
        if numbers[i] < 0:
            numbers[i] = 0.0
            count += 1
    return count


def main():
    try:
        n = int(input("Размер массива: "))
        if n < 1:
            raise ValueError("Размер должен быть положительным")
        numbers = list(map(float, input("Числа через пробел: ").split()))
        if len(numbers) != n or not all(math.isfinite(x) for x in numbers):
            raise ValueError("Ожидается N конечных вещественных чисел")
        count = replace_negative(numbers)
        print("Массив:", *numbers)
        print("Замен:", count)
    except ValueError as exc:
        print("Ошибка:", exc)


if __name__ == "__main__":
    main()
