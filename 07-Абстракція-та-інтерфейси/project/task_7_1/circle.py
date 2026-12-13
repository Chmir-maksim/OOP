"""Коло."""

import math

from project.task_7_1.shape import Shape


class Circle(Shape):
    """Коло заданого радіуса."""

    def __init__(self, radius: float) -> None:
        """Створити коло з додатним радіусом."""
        self._radius = self._positive(radius)

    def area(self) -> float:
        """Повернути площу круга."""
        return math.pi * self._radius**2

    def perimeter(self) -> float:
        """Повернути довжину кола."""
        return 2 * math.pi * self._radius
