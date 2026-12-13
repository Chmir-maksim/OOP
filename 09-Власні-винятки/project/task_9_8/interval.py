"""Числовий інтервал з інваріантом."""

from project.task_9_8.errors import InvariantError


class Interval:
    """Інтервал [lo, hi], для якого завжди lo <= hi."""

    def __init__(self, lo: float, hi: float) -> None:
        """Створити інтервал із коректними межами."""
        self._update(lo, hi, "__init__")

    @property
    def lo(self) -> float:
        """Нижня межа."""
        return self._lo

    @property
    def hi(self) -> float:
        """Верхня межа."""
        return self._hi

    def shift(self, d: float) -> None:
        """Зсунути обидві межі на d."""
        self._update(self._lo + d, self._hi + d, "shift")

    def widen(self, k: float) -> None:
        """Розширити на k в обидва боки (від'ємне k звужує)."""
        self._update(self._lo - k, self._hi + k, "widen")

    def set_lo(self, x: float) -> None:
        """Задати нову нижню межу."""
        self._update(x, self._hi, "set_lo")

    def _update(self, lo: float, hi: float, operation: str) -> None:
        """Спочатку перевірити нові межі, і лише потім змінити стан."""
        # 'not lo <= hi' також відхиляє NaN.
        if not lo <= hi:
            raise InvariantError(lo, hi, operation)
        self._lo = lo
        self._hi = hi
