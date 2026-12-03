class Student:
    # Атрибуты класса
    university = "КазНУ"
    students_count = 0

    # Конструктор
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.students_count += 1

    # Метод экземпляра
    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Возраст: {self.age}")
        print(f"Университет: {Student.university}")

    # Метод класса
    @classmethod
    def show_students_count(cls):
        print(f"Количество студентов: {cls.students_count}")

    # Статический метод
    @staticmethod
    def is_adult(age):
        return age >= 18


# Создаем студентов
student1 = Student("Айжан", 20)
student2 = Student("Али", 17)
student3 = Student("Дана", 19)

# Метод экземпляра
student1.show_info()
print()

student2.show_info()
print()

# Метод класса
Student.show_students_count()
print()

# Статический метод
print(Student.is_adult(20))
print(Student.is_adult(17))