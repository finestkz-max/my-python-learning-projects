class Cat:
    def move(self):
        print("ходит")

    def sound(self):
        print("мяу")


class Dog:
    def move(self):
        print("бегает")

    def sound(self):
        print("гав")


class Bird:
    def move(self):
        print("летает")

    def sound(self):
        print("чирик")


# Список животных
animals = [Cat(), Dog(), Bird()]

# Полиморфизм
for animal in animals:
    animal.move()
    animal.sound()