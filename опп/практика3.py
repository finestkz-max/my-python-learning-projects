class Cat:
    def sound(self):
        print("мяу")

    def move(self):
        print("ходит")


class Dog:
    def sound(self):
        print("гав")

    def move(self):
        print("бегает")


class Bird:
    def sound(self):
        print("чирик")

    def move(self):
        print("летает")


class Cow:
    def sound(self):
        print("муу")

    def move(self):
        print("ходит")


animals = [Cat(), Dog(), Bird(), Cow()]

for animal in animals:
    print(type(animal).__name__)
    animal.sound()
    animal.move()
    print()