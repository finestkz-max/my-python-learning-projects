class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"Книга: {self.title}, Автор: {self.author}, Год: {self.year}"


# Создание объектов
book1 = Book("1984", "Оруэлл", 1949)
book2 = Book("Мастер и Маргарита", "Булгаков", 1967)
book3 = Book("Гарри Поттер", "Роулинг", 1997)

# Вывод объектов
print(book1)
print(book2)
print(book3)