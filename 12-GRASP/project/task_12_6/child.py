"""Дитячий квиток (задача 12.6)."""

from project.task_12_6.ticket import Ticket


class Child(Ticket):
    """Дитячий квиток.

    GRASP: Polymorphism. Власна реалізація price(): половина ціни.
    """

    def price(self, base: float) -> float:
        """Повернути 50 % базової ціни."""
        return base * 0.5
