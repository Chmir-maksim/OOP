"""Зілля."""

from project.task_5_10.item import Item, require_non_negative


class Potion(Item):
    """Зілля."""

    def __init__(self, name: str, weight: float, healing: float) -> None:
        """Викликати конструктор Item та зберегти показник "Лікування"."""
        super().__init__(name, weight)
        self.healing: float = require_non_negative(healing, "Лікування")

    def describe(self) -> str:
        """Розширити базовий опис."""
        return f"{super().describe()}, лікування: {self.healing:g}"
