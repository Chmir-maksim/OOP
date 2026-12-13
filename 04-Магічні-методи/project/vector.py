"""Задача 4.1: двовимірний вектор."""
from __future__ import annotations

import math
from numbers import Real


def _is_number(value: object) -> bool:
    """Чи є значення дійсним числом (bool не вважаємо числом)."""
    return isinstance(value, Real) and not isinstance(value, bool)


class Vector:
    """2D-вектор з перевантаженими арифметичними операторами."""

    def __init__(self, x: float, y: float) -> None:
        if not (_is_number(x) and _is_number(y)):
            raise TypeError("Координати мають бути числами")
        if not (math.isfinite(x) and math.isfinite(y)):
            raise ValueError("Координати мають бути скінченними")
        self._x = x
        self._y = y

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    def __str__(self) -> str:
        return f"({self._x}, {self._y})"

    def __repr__(self) -> str:
        return f"Vector({self._x!r}, {self._y!r})"

    def __add__(self, other: object) -> Vector:
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x + other._x, self._y + other._y)

    def __sub__(self, other: object) -> Vector:
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x - other._x, self._y - other._y)

    def __mul__(self, k: object) -> Vector:
        if not _is_number(k):
            return NotImplemented
        return Vector(self._x * k, self._y * k)

    # число * вектор
    __rmul__ = __mul__

    def __neg__(self) -> Vector:
        return Vector(-self._x, -self._y)

    def __abs__(self) -> float:
        return math.hypot(self._x, self._y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return self._x == other._x and self._y == other._y

    def __hash__(self) -> int:
        return hash((self._x, self._y))

    def dot(self, other: Vector) -> float:
        """Скалярний добуток."""
        if not isinstance(other, Vector):
            raise TypeError("Скалярний добуток визначено лише для Vector")
        return self._x * other._x + self._y * other._y
