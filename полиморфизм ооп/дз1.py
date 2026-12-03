class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    # Свойство age
    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if 0 <= value <= 100:
            self.__age = value
        else:
            print("Ошибка: возраст должен быть от 0 до 100.")

    # Свойство grade
    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, value):
        if 0.0 <= value <= 5.0:
            self.__grade = value
        else:
            print("Ошибка: средний балл должен быть от 0.0 до 5.0.")

    # Метод вывода информации
    def info(self):
        print(f"Имя: {self.name}")
        print(f"Возраст: {self.age}")
        print(f"Средний балл: {self.grade}")


# Создание объекта
student = Student("Айжан", 31, 4.8)

# Вывод информации
student.info()