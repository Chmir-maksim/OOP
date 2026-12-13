"""Задача 3.2: температура."""
from __future__ import annotations

ABSOLUTE_ZERO_C: float = -273.15


class Temperature:
    """Температура в °C з обчислюваним представленням у °F."""

    def __init__(self, celsius: float = 0.0) -> None:
        """Створює температуру за значенням у градусах Цельсія."""
        self._celsius: float = 0.0
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Температура в градусах Цельсія."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        """Встановлює °C; значення нижче -273.15 заборонене."""
        if value < ABSOLUTE_ZERO_C:
            raise ValueError("Температура нижча за абсолютний нуль")
        self._celsius = float(value)

    @property
    def fahrenheit(self) -> float:
        """Температура в градусах Фаренгейта (обчислюється)."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        """Встановлює температуру через °F (з перевіркою через celsius)."""
        self.celsius = (value - 32) * 5 / 9
