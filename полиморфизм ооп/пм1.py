class Cleaner:
    def perform_duty(self):
        return "Убирает помещение"


class Cook:
    def perform_duty(self):
        return "Готовит еду"


class Security:
    def perform_duty(self):
        return "Охраняет объект"


# Список работников
workers = [Cleaner(), Cook(), Security()]

# Полиморфизм
for worker in workers:
    print(type(worker).__name__, "-", worker.perform_duty())