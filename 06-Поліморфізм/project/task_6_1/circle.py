"""Коло."""

import math

from project.task_6_1.shape import Shape, check_positive


class Circle(Shape):
    """Коло із заданим радіусом."""

    def __init__(self, radius: float) -> None:
        """Зберегти додатний радіус."""
        self.radius: float = check_positive(radius, "Радіус")

    def area(self) -> float:
        """Площа кола."""
        return math.pi * self.radius**2

    def perimeter(self) -> float:
        """Довжина кола."""
        return 2 * math.pi * self.radius
