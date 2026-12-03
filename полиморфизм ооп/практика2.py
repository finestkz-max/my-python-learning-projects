class Phone:
    def power_on(self):
        print("Телефон включен")


class Laptop:
    def power_on(self):
        print("Ноутбук включен")


class Tablet:
    def power_on(self):
        print("Планшет включен")


# Список устройств
devices = [Phone(), Laptop(), Tablet()]

# Полиморфизм
for device in devices:
    device.power_on()