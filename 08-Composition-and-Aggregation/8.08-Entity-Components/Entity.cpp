class Health:
    def __init__(self, hp):
        self.hp = hp


class Mover:
    def __init__(self, speed):
        self.speed = speed


class Attacker:
    def __init__(self, damage):
        self.damage = damage


class Entity:
    def __init__(self, *components):
        self.components = {}

        for component in components:
            self.components[type(component)] = component

    def has(self, component_type):
        return component_type in self.components

    def get(self, component_type):
        return self.components.get(component_type)


def attack(a, b):
    attacker = a.get(Attacker)
    health = b.get(Health)

    if attacker is None:
        raise TypeError("Об'єкт не має компонента Attacker")

    if health is None:
        raise TypeError("Ціль не має компонента Health")

    health.hp -= attacker.damage

    if health.hp < 0:
        health.hp = 0

    print(f"Завдано {attacker.damage} шкоди. Здоров'я: {health.hp}")


orc = Entity(
    Health(100),
    Mover(10),
    Attacker(25)
)

tower = Entity(
    Health(200),
    Attacker(40)
)

rock = Entity(
    Health(50)
)

attack(orc, tower)
attack(orc, rock)
