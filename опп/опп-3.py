# Базовый класс
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_info(self):
        print("Имя:", self.name)
        print("Зарплата:", self.salary)


# Дочерний класс Manager
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def show_info(self):
        print("Менеджер:", self.name)
        print("Зарплата:", self.salary)
        print("Отдел:", self.department)
        print()


# Дочерний класс Programmer
class Programmer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def show_info(self):
        print("Программист:", self.name)
        print("Зарплата:", self.salary)
        print("Язык программирования:", self.language)
        print()


# Дочерний класс Designer
class Designer(Employee):
    def __init__(self, name, salary, editor):
        super().__init__(name, salary)
        self.editor = editor

    def show_info(self):
        print("Дизайнер:", self.name)
        print("Зарплата:", self.salary)
        print("Графический редактор:", self.editor)
        print()


# Создание объектов
manager = Manager("Иван", 500000, "IT")
programmer = Programmer("Алексей", 600000, "Python")
designer = Designer("Мария", 450000, "Photoshop")

# Демонстрация работы
employees = [manager, programmer, designer]

for employee in employees:
    employee.show_info()