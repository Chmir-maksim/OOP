"""Абстрактний транспортний засіб."""

import math
from abc import ABC, abstractmethod
from numbers import Real


class Vehicle(ABC):
    """Транспорт із максимальною швидкістю (км/год)."""

    @staticmethod
    def _number(value: float) -> float:
        """Перевірити, що значення є скінченним числом."""
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("Значення має бути числом")
        if not math.isfinite(value):
            raise ValueError("Значення має бути скінченним")
        return float(value)

    @classmethod
    def _speed(cls, value: float) -> float:
        """Перевірити, що швидкість додатна."""
        speed = cls._number(value)
        if speed <= 0:
            raise ValueError("Швидкість має бути додатною")
        return speed

    @property
    @abstractmethod
    def max_speed(self) -> float:
        """Максимальна швидкість у км/год."""

    def travel_time(self, km: float) -> float:
        """Повернути час у годинах на km кілометрів."""
        distance = self._number(km)
        if distance < 0:
            raise ValueError("Відстань не може бути від'ємною")
        return distance / self.max_speed
