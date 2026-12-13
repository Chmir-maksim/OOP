"""Трикутник."""

import math

from project.task_6_1.shape import Shape, check_positive


class Triangle(Shape):
    """Трикутник за трьома сторонами."""

    def __init__(self, a: float, b: float, c: float) -> None:
        """Зберегти сторони та перевірити нерівність трикутника."""
        self.a: float = check_positive(a, "Сторона a")
        self.b: float = check_positive(b, "Сторона b")
        self.c: float = check_positive(c, "Сторона c")
        low, middle, high = sorted((self.a, self.b, self.c))
        if low + middle <= high:
            raise ValueError("Трикутник із такими сторонами не існує")

    def area(self) -> float:
        """Площа за формулою Герона."""
        half = self.perimeter() / 2
        return math.sqrt(half * (half - self.a) * (half - self.b) * (half - self.c))

    def perimeter(self) -> float:
        """Сума сторін."""
        return self.a + self.b + self.c
