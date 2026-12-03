class Rectangle:
    # Конструктор
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Метод вычисления площади
    def area(self):
        return self.width * self.height

    # Сравнение на равенство
    def __eq__(self, other):
        return self.area() == other.area()

    # Больше
    def __gt__(self, other):
        return self.area() > other.area()

    # Меньше
    def __lt__(self, other):
        return self.area() < other.area()

    # Сложение прямоугольников
    def __add__(self, other):
        return Rectangle(self.width + other.width,
                         self.height + other.height)

    # Красивый вывод
    def __str__(self):
        return (f"Ширина: {self.width}, "
                f"Высота: {self.height}, "
                f"Площадь: {self.area()}")


# Создаем объекты
rect1 = Rectangle(4, 5)
rect2 = Rectangle(3, 6)

# Проверка сравнения
print(rect1 == rect2)
print(rect1 > rect2)
print(rect1 < rect2)

print()

# Проверка сложения
rect3 = rect1 + rect2
print(rect3)