"""Базова фігура."""

from abc import ABC, abstractmethod


class Shape(ABC):
    """Абстрактна фігура з площею."""

    @abstractmethod
    def area(self) -> float:
        """Повернути площу."""

    def describe(self) -> str:
        """Повернути назву класу та площу."""
        return f"{type(self).__name__}: площа {self.area():g}"
