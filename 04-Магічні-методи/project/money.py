"""Задача 4.9: гроші (копійки + валюта)."""
from __future__ import annotations

from functools import total_ordering
from numbers import Real


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


@total_ordering
class Money:
    """Сума в копійках із валютою."""

    def __init__(self, kopecks: int, currency: str = "UAH") -> None:
        if not _is_int(kopecks):
            raise TypeError("Сума в копійках має бути цілою")
        if not isinstance(currency, str):
            raise TypeError("Валюта має бути рядком")
        if len(currency) != 3 or not currency.isalpha():
            raise ValueError("Валюта — 3-літерний код")
        self._kopecks = kopecks
        self._currency = currency.upper()

    @property
    def kopecks(self) -> int:
        return self._kopecks

    @property
    def currency(self) -> str:
        return self._currency

    def __str__(self) -> str:
        sign = "-" if self._kopecks < 0 else ""
        whole, frac = divmod(abs(self._kopecks), 100)
        return f"{sign}{whole}.{frac:02d} {self._currency}"

    def __repr__(self) -> str:
        return f"Money({self._kopecks}, {self._currency!r})"

    def _check(self, other: Money) -> None:
        if self._currency != other._currency:
            raise ValueError(
                f"Різні валюти: {self._currency} і {other._currency}")

    def __add__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self._kopecks + other._kopecks, self._currency)

    def __radd__(self, other: object) -> Money:
        if other == 0 and _is_int(other):  # для sum(...)
            return Money(self._kopecks, self._currency)
        return NotImplemented

    def __sub__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self._kopecks - other._kopecks, self._currency)

    def __mul__(self, k: object) -> Money:
        if not isinstance(k, Real) or isinstance(k, bool):
            return NotImplemented
        return Money(round(self._kopecks * k), self._currency)

    __rmul__ = __mul__

    def __neg__(self) -> Money:
        return Money(-self._kopecks, self._currency)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return (self._kopecks, self._currency) == (other._kopecks, other._currency)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return self._kopecks < other._kopecks

    def __hash__(self) -> int:
        return hash((self._kopecks, self._currency))

    def __bool__(self) -> bool:
        return self._kopecks != 0
