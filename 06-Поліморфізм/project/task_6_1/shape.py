"""Абстрактна фігура."""

import math
from abc import ABC, abstractmethod
from numbers import Real


def check_positive(value: float, label: str) -> float:
    """Перевірити, що значення є скінченним додатним числом."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{label}: очікується число")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{label}: очікується додатне скінченне число")
    return float(value)


class Shape(ABC):
    """Спільний інтерфейс усіх фігур."""

    @abstractmethod
    def area(self) -> float:
        """Повернути площу."""

    @abstractmethod
    def perimeter(self) -> float:
        """Повернути периметр."""
