"""Броня."""

from project.task_5_10.item import Item, require_non_negative


class Armor(Item):
    """Броня."""

    def __init__(self, name: str, weight: float, defense: float) -> None:
        """Викликати конструктор Item та зберегти показник "Захист"."""
        super().__init__(name, weight)
        self.defense: float = require_non_negative(defense, "Захист")

    def describe(self) -> str:
        """Розширити базовий опис."""
        return f"{super().describe()}, захист: {self.defense:g}"
