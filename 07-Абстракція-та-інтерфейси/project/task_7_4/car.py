"""Автомобіль."""

from project.task_7_4.vehicle import Vehicle


class Car(Vehicle):
    """Легковий автомобіль."""

    def __init__(self, max_speed: float = 180) -> None:
        """Створити автомобіль із додатною швидкістю."""
        self._max_speed = self._speed(max_speed)

    @property
    def max_speed(self) -> float:
        """Максимальна швидкість автомобіля."""
        return self._max_speed
