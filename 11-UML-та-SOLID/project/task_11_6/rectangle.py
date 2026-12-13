"""Прямокутник."""

from dataclasses import dataclass, replace

from project.task_11_6.shape import Shape
from project.validation import require_number


@dataclass(frozen=True)
class Rectangle(Shape):
    """Незмінний прямокутник із незалежними сторонами."""

    width: float
    height: float

    def __post_init__(self) -> None:
        """Перевіряє, що сторони невід'ємні."""
        require_number(self.width, "width", 0)
        require_number(self.height, "height", 0)

    def area(self) -> float:
        """Площа."""
        return self.width * self.height

    def with_width(self, width: float) -> "Rectangle":
        """Новий прямокутник з іншою шириною."""
        return replace(self, width=width)

    def with_height(self, height: float) -> "Rectangle":
        """Новий прямокутник з іншою висотою."""
        return replace(self, height=height)
