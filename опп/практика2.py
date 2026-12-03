class Plane:
    def move(self):
        print("Самолёт летит")


class Train:
    def move(self):
        print("Поезд едет")


class Ship:
    def move(self):
        print("Корабль плывёт")


# Список транспорта
vehicles = [Plane(), Train(), Ship()]

# Утиная типизация
for vehicle in vehicles:
    vehicle.move()