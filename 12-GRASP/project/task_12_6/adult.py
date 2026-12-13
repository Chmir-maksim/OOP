"""Дорослий квиток (задача 12.6)."""

from project.task_12_6.ticket import Ticket


class Adult(Ticket):
    """Дорослий квиток.

    GRASP: Polymorphism. Власна реалізація price(): повна ціна.
    """

    def price(self, base: float) -> float:
        """Повернути 100 % базової ціни."""
        return base
