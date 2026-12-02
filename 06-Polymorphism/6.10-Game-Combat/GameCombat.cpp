class Character:
    def attack(self):
        raise NotImplementedError


class Warrior(Character):
    def attack(self):
        return 20


class Mage(Character):
    def __init__(self, mana):
        self.mana = mana

    def attack(self):
        if self.mana >= 10:
            self.mana -= 10
            return 30
        return 5


class Archer(Character):
    def __init__(self, dice):
        self.dice = dice

    def attack(self):
        if self.dice() <= 2:
            return 0
        return 15


def battle(team, hp):
    rounds = 0

    while hp > 0:
        damage = 0

        for character in team:
            damage += character.attack()

        rounds += 1

        if damage == 0:
            return None

        hp -= damage

    return rounds


team = [
    Warrior(),
    Mage(30),
    Archer(lambda: 5)
]

result = battle(team, 200)

if result is None:
    print("Команда не змогла перемогти")
else:
    print("Перемога! Кількість раундів:", result)
