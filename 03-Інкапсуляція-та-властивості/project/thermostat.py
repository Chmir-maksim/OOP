"""Задача 3.6: термостат."""
from __future__ import annotations


class Thermostat:
    """Термостат із цільовою температурою, обмеженою діапазоном."""

    def __init__(self, min_t: float, max_t: float, target: float | None = None) -> None:
        """Створює термостат; min_t має бути меншим за max_t."""
        if min_t >= max_t:
            raise ValueError("min_t має бути меншим за max_t")
        self._min_t: float = min_t
        self._max_t: float = max_t
        self._target: float = min_t
        self.target = min_t if target is None else target

    @property
    def min_t(self) -> float:
        """Нижня межа діапазону (лише читання)."""
        return self._min_t

    @property
    def max_t(self) -> float:
        """Верхня межа діапазону (лише читання)."""
        return self._max_t

    @property
    def target(self) -> float:
        """Цільова температура."""
        return self._target

    @target.setter
    def target(self, value: float) -> None:
        """Встановлює ціль, обмежуючи (clamp) її діапазоном [min_t, max_t]."""
        self._target = max(self._min_t, min(self._max_t, value))

    def heating_needed(self, current: float) -> bool:
        """Повертає True, якщо поточна температура нижча за цільову."""
        return current < self._target
