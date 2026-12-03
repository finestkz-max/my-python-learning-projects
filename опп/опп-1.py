# Базовый класс
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} ест")

    def sleep(self):
        print(f"{self.name} спит")


# Дочерний класс Dog
class Dog(Animal):
    def sound(self):
        print(f"{self.name} говорит: Гав")


# Дочерний класс Cat
class Cat(Animal):
    def sound(self):
        print(f"{self.name} говорит: Мяу")


# Дочерний класс Parrot
class Parrot(Animal):
    def sound(self):
        print(f"{self.name} говорит: Чирик")


# Создание объектов
dog = Dog("Шарик")
cat = Cat("Мурка")
parrot = Parrot("Кеша")

# Демонстрация работы
dog.eat()
dog.sleep()
dog.sound()

cat.sound()

parrot.sound()