"""Готові набори компонентів."""

from project.task_8_8.entity import Entity


class Orc(Entity):
    """Орк: Health, Mover, Attacker (компонентний підхід, композиція)."""

    def __init__(self, name: str = "Орк") -> None:
        """Створити орка."""
        super().__init__(name, hp=100, speed=2, damage=25)


class Tower(Entity):
    """Вежа: Health та Attacker (компонентний підхід, композиція)."""

    def __init__(self, name: str = "Вежа") -> None:
        """Створити вежу."""
        super().__init__(name, hp=200, damage=40)


class Rock(Entity):
    """Камінь: лише Health (компонентний підхід, композиція)."""

    def __init__(self, name: str = "Камінь") -> None:
        """Створити камінь."""
        super().__init__(name, hp=50)
