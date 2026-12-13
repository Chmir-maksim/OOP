"""Прямокутник."""

from project.task_6_1.shape import Shape, check_positive


class Rectangle(Shape):
    """Прямокутник зі сторонами width і height."""

    def __init__(self, width: float, height: float) -> None:
        """Зберегти додатні сторони."""
        self.width: float = check_positive(width, "Ширина")
        self.height: float = check_positive(height, "Висота")

    def area(self) -> float:
        """Площа прямокутника."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Периметр прямокутника."""
        return 2 * (self.width + self.height)
