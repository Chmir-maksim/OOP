"""Базовий транспортний засіб."""

from abc import ABC, abstractmethod


def require_non_negative(value: float, label: str) -> float:
    """Перевірити, що value є скінченним невід'ємним числом."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label}: очікується число")
    if not 0 <= value < float("inf"):
        raise ValueError(f"{label}: значення має бути скінченним і невід'ємним")
    return float(value)


class Vehicle(ABC):
    """Транспортний засіб з маркою та швидкістю."""

    def __init__(self, brand: str, speed: float) -> None:
        """Зберегти марку та швидкість у км/год."""
        if not isinstance(brand, str):
            raise TypeError("Марка має бути рядком")
        if not brand.strip():
            raise ValueError("Марка не може бути порожньою")
        self.brand: str = brand.strip()
        self.speed: float = require_non_negative(speed, "Швидкість")

    @abstractmethod
    def wheels(self) -> int:
        """Повернути кількість коліс."""

    def describe(self) -> str:
        """Повернути загальний опис."""
        return f"{self.brand}: {self.speed:g} км/год, коліс: {self.wheels()}"
