class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.__speed = 0  # приватный атрибут

    def info(self):
        print(f"Марка: {self.brand}")
        print(f"Модель: {self.model}")
        print(f"Год выпуска: {self.year}")
        print(f"Скорость: {self.__speed} км/ч")

    def accelerate(self, speed):
        if speed > 0:
            self.__speed += speed
            print(f"Скорость увеличена до {self.__speed} км/ч")

    def brake(self, speed):
        if speed > 0:
            self.__speed -= speed
            if self.__speed < 0:
                self.__speed = 0
            print(f"Скорость уменьшена до {self.__speed} км/ч")

    def stop(self):
        self.__speed = 0
        print("Автомобиль остановлен.")


# Создание объекта
car1 = Car("Toyota", "Camry", 2022)

# Проверка работы методов
car1.info()
print()

car1.accelerate(50)
car1.accelerate(20)

car1.brake(30)

car1.stop()

print()
car1.info()