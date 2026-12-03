class Teacher:
    def work(self):
        print("Учитель ведёт урок")


class Doctor:
    def work(self):
        print("Врач принимает пациентов")


class Driver:
    def work(self):
        print("Водитель управляет транспортом")


# Список работников
workers = [Teacher(), Doctor(), Driver()]

# Полиморфизм
for worker in workers:
    worker.work()