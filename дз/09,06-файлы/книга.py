def save_books():
    books = []

    for i in range(5):
        book = input(f"Введите книгу {i + 1}: ")
        books.append(book)

    with open("books.txt", "w", encoding="utf-8") as f:
        for book in books:
            f.write(book + "\n")


def show_books():
    with open("books.txt", "r", encoding="utf-8") as f:
        books = f.readlines()

    print("\nВаши любимые книги:")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book.strip()}")


save_books()
show_books()