"""Задача 1.1: точка на площині."""
import math


def _check_number(value: float, name: str) -> float:
    """Перевіряє, що значення — скінченне число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")
    if not math.isfinite(value):
        raise ValueError(f"{name} має бути скінченним")
    return value


class Point:
    """Точка на площині з координатами (x, y)."""

    def __init__(self, x: float = 0, y: float = 0) -> None:
        self.x: float = _check_number(x, "x")
        self.y: float = _check_number(y, "y")

    def distance_to(self, other: "Point") -> float:
        """Відстань до іншої точки."""
        if not isinstance(other, Point):
            raise TypeError("other має бути об'єктом Point")
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float) -> None:
        """Зсуває точку на (dx, dy)."""
        self.x += _check_number(dx, "dx")
        self.y += _check_number(dy, "dy")

    def is_origin(self) -> bool:
        """Чи це початок координат."""
        return self.x == 0 and self.y == 0

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"
