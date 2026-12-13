"""Задача 2.2: температура."""
import math


class Temperature:
    """Температура в градусах Цельсія (не нижче абсолютного нуля)."""

    ABSOLUTE_ZERO: float = -273.15

    def __init__(self, celsius: float = 0) -> None:
        """Створює температуру в °C."""
        if not Temperature.is_valid(celsius):
            raise ValueError("температура нижча за абсолютний нуль або не є числом")
        self.celsius: float = celsius

    @staticmethod
    def is_valid(c: float) -> bool:
        """Чи є c припустимою температурою (число >= -273.15 °C)."""
        return (
            isinstance(c, (int, float))
            and not isinstance(c, bool)
            and math.isfinite(c)
            and c >= Temperature.ABSOLUTE_ZERO
        )

    @classmethod
    def from_fahrenheit(cls, f: float) -> "Temperature":
        """Створює температуру з °F."""
        if isinstance(f, bool) or not isinstance(f, (int, float)):
            raise TypeError("f має бути числом")
        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k: float) -> "Temperature":
        """Створює температуру з K."""
        if isinstance(k, bool) or not isinstance(k, (int, float)):
            raise TypeError("k має бути числом")
        return cls(k - 273.15)

    def to_fahrenheit(self) -> float:
        """Повертає температуру в °F."""
        return self.celsius * 9 / 5 + 32
