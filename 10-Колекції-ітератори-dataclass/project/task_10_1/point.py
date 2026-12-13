"""Точка на площині."""

import math
from dataclasses import dataclass


@dataclass(order=True)
class Point:
    """Точка з координатами; порівнюється як кортеж (x, y)."""

    x: float
    y: float

    def __post_init__(self) -> None:
        """Перевірити, що координати є скінченними числами."""
        for value in (self.x, self.y):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("Координата має бути числом")
            if not math.isfinite(value):
                raise ValueError("Координата має бути скінченною")
