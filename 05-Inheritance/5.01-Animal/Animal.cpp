class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Тварина видає звук"

    def intro(self):
        print(f"Я {self.name}. {self.speak()}")


class Dog(Animal):
    def speak(self):
        return "Гав-гав!"


class Cat(Animal):
    def speak(self):
        return "Няв-няв!"


class Cow(Animal):
    def speak(self):
        return "Му-у!"


animals = [
    Dog("Собака"),
    Cat("Кіт"),
    Cow("Корова")
]

for animal in animals:
    animal.intro()
