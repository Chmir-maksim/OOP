"""Задача 4.2: звичайний дріб."""
from __future__ import annotations

from functools import total_ordering
from math import gcd


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


@total_ordering
class Fraction:
    """Дріб, що автоматично скорочується; знаменник завжди > 0."""

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        if not (_is_int(numerator) and _is_int(denominator)):
            raise TypeError("Чисельник і знаменник мають бути цілими")
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        if denominator < 0:
            numerator, denominator = -numerator, -denominator
        g = gcd(numerator, denominator)
        self._num = numerator // g
        self._den = denominator // g

    @property
    def numerator(self) -> int:
        return self._num

    @property
    def denominator(self) -> int:
        return self._den

    def __str__(self) -> str:
        return str(self._num) if self._den == 1 else f"{self._num}/{self._den}"

    def __repr__(self) -> str:
        return f"Fraction({self._num}, {self._den})"

    @staticmethod
    def _coerce(other: object) -> Fraction | None:
        if isinstance(other, Fraction):
            return other
        if _is_int(other):
            return Fraction(other)
        return None

    def __add__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Fraction(self._num * o._den + o._num * self._den, self._den * o._den)

    __radd__ = __add__

    def __sub__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Fraction(self._num * o._den - o._num * self._den, self._den * o._den)

    def __rsub__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return o - self

    def __mul__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Fraction(self._num * o._num, self._den * o._den)

    __rmul__ = __mul__

    def __truediv__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        if o._num == 0:
            raise ZeroDivisionError("Ділення на нульовий дріб")
        return Fraction(self._num * o._den, self._den * o._num)

    def __rtruediv__(self, other: object) -> Fraction:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return o / self

    def __neg__(self) -> Fraction:
        return Fraction(-self._num, self._den)

    def __eq__(self, other: object) -> bool:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return self._num == o._num and self._den == o._den

    def __lt__(self, other: object) -> bool:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return self._num * o._den < o._num * self._den

    def __hash__(self) -> int:
        # узгоджено з порівнянням Fraction(n) == n
        return hash(self._num) if self._den == 1 else hash((self._num, self._den))

    def __float__(self) -> float:
        return self._num / self._den
