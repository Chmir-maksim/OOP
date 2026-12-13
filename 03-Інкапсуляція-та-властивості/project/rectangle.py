"""Задача 3.5: прямокутник."""
from __future__ import annotations


class Rectangle:
    """Прямокутник з додатними сторонами та обчислюваними площею/периметром."""

    def __init__(self, width: float, height: float) -> None:
        """Створює прямокутник зі сторонами width і height."""
        self._width: float = 0.0
        self._height: float = 0.0
        self.width = width
        self.height = height

    @staticmethod
    def _check(value: float, label: str) -> float:
        """Перевіряє, що сторона додатна."""
        if value <= 0:
            raise ValueError(f"{label} має бути додатною")
        return float(value)

    @property
    def width(self) -> float:
        """Ширина (> 0)."""
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        """Встановлює ширину; лише додатні значення."""
        self._width = self._check(value, "Ширина")

    @property
    def height(self) -> float:
        """Висота (> 0)."""
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        """Встановлює висоту; лише додатні значення."""
        self._height = self._check(value, "Висота")

    @property
    def area(self) -> float:
        """Площа (обчислюється)."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Периметр (обчислюється)."""
        return 2 * (self._width + self._height)
