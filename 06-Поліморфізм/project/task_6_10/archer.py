"""Лучник."""

import random
from collections.abc import Callable

from project.task_6_10.character import Character, check_int


def roll_d6() -> int:
    """Кинути шестигранний кубик."""
    return random.randint(1, 6)


class Archer(Character):
    """Лучник: якщо на кубику випало 1, це промах."""

    def __init__(
        self, name: str, damage: int = 20, dice: Callable[[], int] = roll_d6
    ) -> None:
        """Створити лучника з функцією-кубиком, що повертає 1-6."""
        super().__init__(name, damage)
        if not callable(dice):
            raise TypeError("Кубик має бути функцією")
        self.dice: Callable[[], int] = dice

    def attack(self) -> int:
        """Повна шкода або 0 у разі промаху."""
        roll = check_int(self.dice(), "Кубик", 1)
        if roll > 6:
            raise ValueError("Кубик має повертати число від 1 до 6")
        return 0 if roll == 1 else self.damage
