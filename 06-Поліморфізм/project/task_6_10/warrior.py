"""Воїн."""

from project.task_6_10.character import Character


class Warrior(Character):
    """Воїн завжди б'є з повною силою."""

    def __init__(self, name: str, damage: int = 15) -> None:
        """Створити воїна."""
        super().__init__(name, damage)

    def attack(self) -> int:
        """Повна шкода."""
        return self.damage
