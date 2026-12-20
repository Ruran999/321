"""ЛР 5, вариант 4: частота слов."""


def normalize(text):
    # Буквы и цифры сохраняются, прочие символы разделяют слова.
    return "".join(ch.lower() if ch.isalnum() else " " for ch in text).split()


def word_frequency(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def main():
    counts = word_frequency(normalize(input("Введите текст: ")))
    if not counts:
        print("В тексте нет слов.")
    for word, count in counts.items():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
