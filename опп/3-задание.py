class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1

    def read(self, pages):
        self.current_page += pages

        if self.current_page > self.pages:
            self.current_page = self.pages

        print(f"Текущая страница: {self.current_page}")

    def reset(self):
        self.current_page = 1
        print("Книга открыта на первой странице.")

    def info(self):
        print(f"Название: {self.title}")
        print(f"Автор: {self.author}")
        print(f"Количество страниц: {self.pages}")
        print(f"Текущая страница: {self.current_page}")


# Создание объекта
book = Book("Гарри Поттер", "Джоан Роулинг", 500)

# Проверка работы методов
book.info()

print("\nЧитаем книгу:")
book.read(50)
book.read(100)
book.read(400)  # не выйдет за пределы 500 страниц

print("\nСброс:")
book.reset()

print("\nИнформация о книге:")
book.info()