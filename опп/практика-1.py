class Student:
    def __init__(self, name, average_grade):
        self.name = name
        self.average_grade = average_grade

    def study(self):
        print(f"{self.name} учится")

    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Средний балл: {self.average_grade}")


# Создание объекта
student1 = Student("Айжан", 4.8)

# Вызов методов
student1.study()
student1.show_info()