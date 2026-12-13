"""Прямокутник."""

from project.task_7_1.shape import Shape


class Rect(Shape):
    """Прямокутник зі сторонами width та height."""

    def __init__(self, width: float, height: float) -> None:
        """Створити прямокутник з додатними сторонами."""
        self._width = self._positive(width)
        self._height = self._positive(height)

    def area(self) -> float:
        """Повернути площу прямокутника."""
        return self._width * self._height

    def perimeter(self) -> float:
        """Повернути периметр прямокутника."""
        return 2 * (self._width + self._height)
