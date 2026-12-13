"""Задача 1.2: прямокутник."""
import math


class Rectangle:
    """Прямокутник із шириною та висотою (обидві додатні)."""

    def __init__(self, width: float, height: float) -> None:
        for name, v in (("width", width), ("height", height)):
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise TypeError(f"{name} має бути числом")
            if not math.isfinite(v) or v <= 0:
                raise ValueError(f"{name} має бути додатним")
        self.width: float = width
        self.height: float = height

    def area(self) -> float:
        """Площа."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Периметр."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Чи є прямокутник квадратом."""
        return self.width == self.height

    def __repr__(self) -> str:
        return f"Rectangle({self.width}, {self.height})"
