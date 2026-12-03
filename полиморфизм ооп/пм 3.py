class Smartphone:
    def connect(self):
        print("Подключение к сети")


class Laptop:
    def connect(self):
        print("Подключение к Wi-Fi")


class Tablet:
    def connect(self):
        print("Подключение к интернету")


# Функция для подключения устройства
def connect_device(device):
    device.connect()


# Создание объектов
phone = Smartphone()
laptop = Laptop()
tablet = Tablet()

# Вызов функции
connect_device(phone)
connect_device(laptop)
connect_device(tablet)