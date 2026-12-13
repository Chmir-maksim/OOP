"""Квадрат."""

from dataclasses import dataclass

from project.task_11_6.shape import Shape
from project.validation import require_number


@dataclass(frozen=True)
class Square(Shape):
    """Незмінний квадрат; НЕ є підкласом Rectangle."""

    side: float

    def __post_init__(self) -> None:
        """Перевіряє сторону."""
        require_number(self.side, "side", 0)

    def area(self) -> float:
        """Площа."""
        return self.side * self.side

    def with_side(self, side: float) -> "Square":
        """Новий квадрат з іншою стороною."""
        return Square(side)
