"""Задача 4.5: комплексні числа."""
from __future__ import annotations

import math
from numbers import Real


def _is_number(value: object) -> bool:
    return isinstance(value, Real) and not isinstance(value, bool)


class Complex:
    """Комплексне число re + im·i."""

    def __init__(self, re: float = 0, im: float = 0) -> None:
        if not (_is_number(re) and _is_number(im)):
            raise TypeError("Дійсна й уявна частини мають бути числами")
        if not (math.isfinite(re) and math.isfinite(im)):
            raise ValueError("Частини мають бути скінченними")
        self._re = re
        self._im = im

    @property
    def re(self) -> float:
        return self._re

    @property
    def im(self) -> float:
        return self._im

    def __str__(self) -> str:
        sign = "-" if self._im < 0 else "+"
        return f"{self._re} {sign} {abs(self._im)}i"

    def __repr__(self) -> str:
        return f"Complex({self._re!r}, {self._im!r})"

    @staticmethod
    def _coerce(other: object) -> Complex | None:
        if isinstance(other, Complex):
            return other
        if _is_number(other):
            return Complex(other, 0)
        return None

    def __add__(self, other: object) -> Complex:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self._re + o._re, self._im + o._im)

    __radd__ = __add__

    def __sub__(self, other: object) -> Complex:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self._re - o._re, self._im - o._im)

    def __rsub__(self, other: object) -> Complex:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return o - self

    def __mul__(self, other: object) -> Complex:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self._re * o._re - self._im * o._im,
                       self._re * o._im + self._im * o._re)

    __rmul__ = __mul__

    def __neg__(self) -> Complex:
        return Complex(-self._re, -self._im)

    def __abs__(self) -> float:
        return math.hypot(self._re, self._im)

    def conjugate(self) -> Complex:
        """Спряжене число."""
        return Complex(self._re, -self._im)

    def __eq__(self, other: object) -> bool:
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return self._re == o._re and self._im == o._im

    def __hash__(self) -> int:
        return hash(complex(self._re, self._im))
