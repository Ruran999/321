"""ЛР 7, вариант 4: сортировка по длине и алфавиту."""


def key(word):
    return len(word), word.casefold(), word


def selection_sort(words):
    items = words.copy()
    comparisons = swaps = 0
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if key(items[j]) < key(items[smallest]):
                smallest = j
        if smallest != i:
            items[i], items[smallest] = items[smallest], items[i]
            swaps += 1
    return items, comparisons, swaps


def binary_search(items, target):
    left, right = 0, len(items) - 1
    comparisons = 0
    result = -1
    while left <= right:
        middle = (left + right) // 2
        comparisons += 1
        if key(items[middle]) < key(target):
            left = middle + 1
        elif key(items[middle]) > key(target):
            right = middle - 1
        else:
            result = middle
            right = middle - 1  # первое совпадение
    return result, comparisons


def main():
    words = input("Слова через пробел: ").split()
    target = input("Искомое слово: ").strip()
    if not words or not target or len(target.split()) != 1:
        print("Ошибка: нужен непустой список и одно искомое слово")
        return
    items, comparisons, swaps = selection_sort(words)
    index, search_comparisons = binary_search(items, target)
    print("Результат:", *items)
    print("Сравнений сортировки:", comparisons, "перестановок:", swaps)
    print("Контроль:", items == sorted(words, key=key))
    print("Индекс (с 0):", index if index >= 0 else "не найдено")
    print("Шагов поиска:", search_comparisons)


if __name__ == "__main__":
    main()
