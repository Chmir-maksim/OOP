"""Коло, яке вміє себе малювати (без наслідування Drawable)."""


class Circle:
    """Коло з цілим додатним радіусом."""

    def __init__(self, radius: int) -> None:
        """Створити коло."""
        if isinstance(radius, bool) or not isinstance(radius, int):
            raise TypeError("Радіус має бути цілим числом")
        if radius <= 0:
            raise ValueError("Радіус має бути додатним")
        self._radius = radius

    def draw(self) -> str:
        """Повернути текстове зображення кола."""
        return f"○ Коло r={self._radius}"
