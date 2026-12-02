class Flyer:
    def move(self):
        return "Літає"


class Swimmer:
    def move(self):
        return "Плаває"


class Walker:
    def move(self):
        return "Ходить"


class Duck(Flyer, Swimmer, Walker):
    def move(self):
        return "Качка: " + super().move()


duck = Duck()

print(duck.move())

print("\nПорядок пошуку методів MRO:")

for cls in Duck.mro():
    print(cls.__name__)
