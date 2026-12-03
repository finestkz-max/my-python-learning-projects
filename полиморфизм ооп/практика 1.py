class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    # Свойство age
    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if 18 <= value <= 65:
            self.__age = value
        else:
            print("Ошибка: возраст должен быть от 18 до 65 лет.")

    # Свойство salary
    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self.__salary = value
        else:
            print("Ошибка: зарплата не может быть отрицательной.")

    # Метод вывода информации
    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Возраст: {self.age}")
        print(f"Зарплата: {self.salary}")


# Создание объекта
emp = Employee("Айжан", 25, 350000)

# Вывод информации
emp.show_info()

# Проверка ограничений
emp.age = 17       # Ошибка
emp.salary = -500  # Ошибка

# Корректные значения
emp.age = 30
emp.salary = 450000

print("\nПосле изменения:")
emp.show_info()