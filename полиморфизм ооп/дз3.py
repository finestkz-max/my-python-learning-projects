class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def __str__(self):
        return f"Car: {self.brand} {self.model} ({self.year})"


class Bike:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def __str__(self):
        return f"Bike: {self.brand} {self.model} ({self.year})"


# Список транспорта
vehicles = [
    Car("Toyota", "Camry", 2022),
    Car("BMW", "X5", 2021),
    Bike("Yamaha", "MT-07", 2023),
    Bike("Honda", "CBR500R", 2022)
]

# Вывод объектов
for vehicle in vehicles:
    print(vehicle)