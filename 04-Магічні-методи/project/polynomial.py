"""Задача 4.6: многочлен."""
from __future__ import annotations

from numbers import Real
from typing import Sequence


def _is_number(value: object) -> bool:
    return isinstance(value, Real) and not isinstance(value, bool)


def _fmt(value: float) -> str:
    return str(value) if isinstance(value, int) else f"{value:g}"


class Polynomial:
    """Многочлен a0 + a1·x + a2·x² + … (коефіцієнти від a0)."""

    def __init__(self, coeffs: Sequence[float]) -> None:
        if isinstance(coeffs, (str, bytes)) or not isinstance(coeffs, Sequence):
            raise TypeError("Коефіцієнти мають бути послідовністю")
        if len(coeffs) == 0:
            raise ValueError("Потрібен принаймні один коефіцієнт")
        if not all(_is_number(c) for c in coeffs):
            raise TypeError("Коефіцієнти мають бути числами")
        c = list(coeffs)
        while len(c) > 1 and c[-1] == 0:  # прибираємо старші нулі
            c.pop()
        self._coeffs = tuple(c)

    @property
    def coeffs(self) -> tuple[float, ...]:
        return self._coeffs

    @property
    def degree(self) -> int:
        """Степінь многочлена (нульовий многочлен має степінь 0)."""
        return len(self._coeffs) - 1

    def __str__(self) -> str:
        parts = ""
        for i, c in enumerate(self._coeffs):
            if c == 0:
                continue
            a = abs(c)
            if i == 0:
                body = _fmt(a)
            else:
                body = ("" if a == 1 else _fmt(a)) + ("x" if i == 1 else f"x^{i}")
            if not parts:
                parts = ("-" if c < 0 else "") + body
            else:
                parts += (" - " if c < 0 else " + ") + body
        return parts or "0"

    def __repr__(self) -> str:
        return f"Polynomial({list(self._coeffs)!r})"

    @staticmethod
    def _coerce(other: object) -> Polynomial | None:
        if isinstance(other, Polynomial):
            return other
        if _is_number(other):
            return Polynomial([other])
        return None

    def __add__(self, other: object) -> Polynomial:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        n = max(len(self._coeffs), len(o._coeffs))
        a = self._coeffs + (0,) * (n - len(self._coeffs))
        b = o._coeffs + (0,) * (n - len(o._coeffs))
        return Polynomial([x + y for x, y in zip(a, b)])

    __radd__ = __add__

    def __mul__(self, other: object) -> Polynomial:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        res = [0] * (len(self._coeffs) + len(o._coeffs) - 1)
        for i, a in enumerate(self._coeffs):
            for j, b in enumerate(o._coeffs):
                res[i + j] += a * b
        return Polynomial(res)

    __rmul__ = __mul__

    def __call__(self, x: float) -> float:
        if not _is_number(x):
            raise TypeError("x має бути числом")
        result = 0
        for c in reversed(self._coeffs):  # схема Горнера
            result = result * x + c
        return result

    def __eq__(self, other: object) -> bool:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return self._coeffs == o._coeffs

    def __hash__(self) -> int:
        return hash(self._coeffs)
