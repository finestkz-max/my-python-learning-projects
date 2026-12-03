class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Проверка на равенство зарплат
    def __eq__(self, other):
        return self.salary == other.salary

    # Больше
    def __gt__(self, other):
        return self.salary > other.salary

    # Меньше
    def __lt__(self, other):
        return self.salary < other.salary


# Создаем объекты
emp1 = Employee("Айжан", 5000)
emp2 = Employee("Али", 7000)
emp3 = Employee("Дана", 5000)

# Проверка операторов
print(emp1 == emp2)
print(emp1 == emp3)

print(emp1 < emp2)
print(emp2 > emp1)
print(emp3 > emp2)