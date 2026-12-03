# Класс Fly
class Fly:
    def fly(self):
        print(f"{self.name} летает")


# Класс Swim
class Swim:
    def swim(self):
        print(f"{self.name} плавает")


# Класс Walk
class Walk:
    def walk(self):
        print(f"{self.name} ходит")


# Класс Duck
class Duck(Fly, Swim, Walk):
    def __init__(self, name):
        self.name = name

    def show_info(self):
        print("Имя:", self.name)


# Создание объекта
duck = Duck("Дональд")

# Демонстрация работы
duck.show_info()
duck.fly()
duck.swim()
duck.walk()