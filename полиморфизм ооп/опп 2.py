# Базовый класс
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Дочерний класс Student
class Student(Person):
    def __init__(self, name, age, group, grade):
        super().__init__(name, age)
        self.group = group
        self.grade = grade

    def show_info(self):
        print("Студент")
        print("Имя:", self.name)
        print("Возраст:", self.age)
        print("Группа:", self.group)
        print("Средний балл:", self.grade)
        print()


# Дочерний класс Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, experience):
        super().__init__(name, age)
        self.subject = subject
        self.experience = experience

    def show_info(self):
        print("Преподаватель")
        print("Имя:", self.name)
        print("Возраст:", self.age)
        print("Предмет:", self.subject)
        print("Стаж:", self.experience)
        print()


# Дочерний класс Director
class Director(Person):
    def __init__(self, name, age, office):
        super().__init__(name, age)
        self.office = office

    def show_info(self):
        print("Директор")
        print("Имя:", self.name)
        print("Возраст:", self.age)
        print("Кабинет:", self.office)
        print()


# Создание объектов
student = Student("Айжан", 31, "PyE-261/2", 4.8)
teacher = Teacher("Иван", 45, "Информатика", 20)
director = Director("Ольга", 50, "101")

# Демонстрация работы
people = [student, teacher, director]

for person in people:
    person.show_info()