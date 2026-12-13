"""Задача 4.4: матриця."""
from __future__ import annotations

from numbers import Real
from typing import Sequence


def _is_number(value: object) -> bool:
    return isinstance(value, Real) and not isinstance(value, bool)


class Matrix:
    """Прямокутна матриця чисел."""

    def __init__(self, rows: Sequence[Sequence[float]]) -> None:
        if isinstance(rows, (str, bytes)) or not isinstance(rows, Sequence):
            raise TypeError("Матриця має бути послідовністю рядків")
        if len(rows) == 0:
            raise ValueError("Матриця не може бути порожньою")
        data = []
        for row in rows:
            if isinstance(row, (str, bytes)) or not isinstance(row, Sequence):
                raise TypeError("Рядок матриці має бути послідовністю")
            data.append(tuple(row))
        width = len(data[0])
        if width == 0:
            raise ValueError("Рядки не можуть бути порожніми")
        if any(len(r) != width for r in data):
            raise ValueError("Усі рядки мають мати однакову довжину")
        if not all(_is_number(v) for r in data for v in r):
            raise TypeError("Елементи матриці мають бути числами")
        self._data = tuple(data)

    @property
    def shape(self) -> tuple[int, int]:
        return len(self._data), len(self._data[0])

    def __str__(self) -> str:
        return "\n".join(" ".join(str(v) for v in r) for r in self._data)

    def __repr__(self) -> str:
        return f"Matrix({[list(r) for r in self._data]!r})"

    def __getitem__(self, key: tuple[int, int]) -> float:
        if not (isinstance(key, tuple) and len(key) == 2):
            raise TypeError("Індекс має бути кортежем (i, j)")
        i, j = key
        return self._data[i][j]

    def __add__(self, other: object) -> Matrix:
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Розміри матриць не збігаються")
        return Matrix([[a + b for a, b in zip(r1, r2)]
                       for r1, r2 in zip(self._data, other._data)])

    def __mul__(self, other: object) -> Matrix:
        if _is_number(other):
            return Matrix([[v * other for v in r] for r in self._data])
        if isinstance(other, Matrix):
            if self.shape[1] != other.shape[0]:
                raise ValueError("Кількість стовпців першої матриці має дорівнювати кількості рядків другої")
            cols = list(zip(*other._data))
            return Matrix([[sum(a * b for a, b in zip(r, c)) for c in cols]
                           for r in self._data])
        return NotImplemented

    def __rmul__(self, other: object) -> Matrix:
        if _is_number(other):
            return self * other
        return NotImplemented

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._data == other._data

    def __hash__(self) -> int:
        return hash(self._data)
