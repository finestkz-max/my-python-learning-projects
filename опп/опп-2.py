# Базовый класс
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Марка:", self.brand)


# Дочерний класс Car
class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def show_info(self):
        print("Марка:", self.brand)
        print("Модель:", self.model)
        print()


# Дочерний класс Truck
class Truck(Vehicle):
    def __init__(self, brand, carrying_capacity):
        super().__init__(brand)
        self.carrying_capacity = carrying_capacity

    def show_info(self):
        print("Марка:", self.brand)
        print("Грузоподъемность:", self.carrying_capacity)
        print()


# Дочерний класс Motorcycle
class Motorcycle(Vehicle):
    def __init__(self, brand, engine_volume):
        super().__init__(brand)
        self.engine_volume = engine_volume

    def show_info(self):
        print("Марка:", self.brand)
        print("Объем двигателя:", self.engine_volume)
        print()


# Создание объектов
car = Car("Toyota", "Camry")
truck = Truck("Volvo", "20 тонн")
motorcycle = Motorcycle("Honda", "600 см³")

# Демонстрация работы
car.show_info()
truck.show_info()
motorcycle.show_info()