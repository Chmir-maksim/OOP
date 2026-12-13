"""Задача 3.9: коло з кешованою площею."""
from __future__ import annotations

import math


class Circle:
    """Коло; площа кешується й перераховується лише після зміни радіуса."""

    def __init__(self, radius: float) -> None:
        """Створює коло з радіусом radius (> 0)."""
        self._radius: float = 0.0
        self._area: float | None = None
        self._compute_count: int = 0
        self.radius = radius

    @property
    def radius(self) -> float:
        """Радіус (> 0)."""
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        """Встановлює радіус і скидає кеш площі."""
        if value <= 0:
            raise ValueError("Радіус має бути додатним")
        self._radius = float(value)
        self._area = None

    @property
    def area(self) -> float:
        """Площа кола (обчислюється один раз для кожного радіуса)."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self._compute_count += 1
        return self._area

    @property
    def compute_count(self) -> int:
        """Скільки разів площу реально обчислювали."""
        return self._compute_count
