"""Задача 4.3: час доби з нормалізацією."""
from __future__ import annotations

from functools import total_ordering


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


@total_ordering
class Time:
    """Час (год, хв, сек); внутрішньо зберігається в секундах."""

    def __init__(self, hours: int = 0, minutes: int = 0, seconds: int = 0) -> None:
        if not (_is_int(hours) and _is_int(minutes) and _is_int(seconds)):
            raise TypeError("Год, хв і сек мають бути цілими")
        if hours < 0 or minutes < 0 or seconds < 0:
            raise ValueError("Складові часу не можуть бути від'ємними")
        # нормалізація: 90 с -> 1 хв 30 с тощо
        self._total = hours * 3600 + minutes * 60 + seconds

    @property
    def total_seconds(self) -> int:
        return self._total

    @property
    def hours(self) -> int:
        return self._total // 3600

    @property
    def minutes(self) -> int:
        return self._total % 3600 // 60

    @property
    def seconds(self) -> int:
        return self._total % 60

    def __str__(self) -> str:
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self) -> str:
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"

    def __add__(self, other: object) -> Time:
        if not isinstance(other, Time):
            return NotImplemented
        return Time(seconds=self._total + other._total)

    def __sub__(self, other: object) -> Time:
        if not isinstance(other, Time):
            return NotImplemented
        # результат не нижче 0
        return Time(seconds=max(0, self._total - other._total))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self) -> int:
        return hash(self._total)
