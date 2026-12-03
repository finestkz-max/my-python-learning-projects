class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} говорит: Гав-гав!")

    def eat(self):
        print(f"{self.name} ест.")

    def sleep(self):
        print(f"{self.name} спит.")


# Создание объекта
dog1 = Dog("Бобик", 3)

# Вызов методов
dog1.bark()
dog1.eat()
dog1.sleep()