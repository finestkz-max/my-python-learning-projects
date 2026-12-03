def file_stats():
    with open("text.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    line_count = len(lines)
    text = "".join(lines)
    words = text.split()

    word_count = len(words)
    char_count = len(text)
    longest_word = max(words, key=len)

    print("Строк:", line_count)
    print("Слов:", word_count)
    print("Символов:", char_count)
    print("Самое длинное слово:", longest_word)


file_stats()