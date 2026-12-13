"""Зброя."""

from project.task_5_10.item import Item, require_non_negative


class Weapon(Item):
    """Зброя."""

    def __init__(self, name: str, weight: float, damage: float) -> None:
        """Викликати конструктор Item та зберегти показник "Шкода"."""
        super().__init__(name, weight)
        self.damage: float = require_non_negative(damage, "Шкода")

    def describe(self) -> str:
        """Розширити базовий опис."""
        return f"{super().describe()}, шкода: {self.damage:g}"
