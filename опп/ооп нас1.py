import math


# Базовый класс
class Shape:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Фигура:", self.name)


# Дочерний класс Circle
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Дочерний класс Rectangle
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


# Дочерний класс Triangle
class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__("Треугольник")
        self.base = base
        self.height = height

    def area(self):
        return (self.base * self.height) / 2


# Создание объектов
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(8, 3)

# Демонстрация работы
figures = [circle, rectangle, triangle]

for figure in figures:
    figure.show_name()
    print("Площадь:", round(figure.area(), 2))
    print()