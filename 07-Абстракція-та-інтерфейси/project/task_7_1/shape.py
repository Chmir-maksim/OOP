"""Абстрактна геометрична фігура."""

import math
from abc import ABC, abstractmethod
from numbers import Real


class Shape(ABC):
    """Спільний інтерфейс геометричних фігур."""

    @staticmethod
    def _positive(value: float) -> float:
        """Перевірити, що розмір є додатним скінченним числом."""
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("Розмір має бути числом")
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Розмір має бути додатним скінченним числом")
        return float(value)

    @abstractmethod
    def area(self) -> float:
        """Повернути площу фігури."""

    @abstractmethod
    def perimeter(self) -> float:
        """Повернути периметр фігури."""

    def describe(self) -> str:
        """Описати фігуру, спираючись лише на абстрактні методи."""
        return (
            f"{type(self).__name__}: площа={self.area():.2f}, "
            f"периметр={self.perimeter():.2f}"
        )
