"""Квиток для літніх людей (задача 12.6)."""

from project.task_12_6.ticket import Ticket


class Senior(Ticket):
    """Квиток для літніх людей.

    GRASP: Polymorphism. Власна реалізація price(): 70 % ціни.
    """

    def price(self, base: float) -> float:
        """Повернути 70 % базової ціни."""
        return base * 0.7
