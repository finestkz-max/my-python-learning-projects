class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return (f"Книга: {self.title}\n"
                f"Автор: {self.author}\n"
                f"Страниц: {self.pages}")

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"


# Создание объектов
book1 = Book("Гарри Поттер", "Дж. Роулинг", 520)
book2 = Book("1984", "Джордж Оруэлл", 328)
book3 = Book("Мастер и Маргарита", "Михаил Булгаков", 470)

# Вывод через print() (__str__)
print(book1)
print()

print(book2)
print()

print(book3)
print()

# Вывод через repr() (__repr__)
print(repr(book1))
print(repr(book2))
print(repr(book3))