"""Компонент руху."""


class Mover:
    """Рух уздовж прямої (компонентний підхід: частина Entity, композиція)."""

    def __init__(self, speed: int) -> None:
        """Створити компонент із додатною швидкістю."""
        if isinstance(speed, bool) or not isinstance(speed, int):
            raise TypeError("Швидкість має бути цілим числом")
        if speed <= 0:
            raise ValueError("Швидкість має бути додатною")
        self._speed = speed
        self._position = 0

    @property
    def position(self) -> int:
        """Поточна позиція."""
        return self._position

    def move(self, direction: int) -> None:
        """Зробити крок: direction дорівнює -1 або 1."""
        if isinstance(direction, bool) or not isinstance(direction, int):
            raise TypeError("Напрямок має бути цілим числом")
        if direction not in (-1, 1):
            raise ValueError("Напрямок має бути -1 або 1")
        self._position += direction * self._speed
