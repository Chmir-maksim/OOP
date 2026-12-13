"""Велосипед."""

from project.task_7_4.vehicle import Vehicle


class Bicycle(Vehicle):
    """Велосипед."""

    def __init__(self, max_speed: float = 25) -> None:
        """Створити велосипед із додатною швидкістю."""
        self._max_speed = self._speed(max_speed)

    @property
    def max_speed(self) -> float:
        """Максимальна швидкість велосипеда."""
        return self._max_speed
