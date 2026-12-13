"""Зворотний відлік як незмінна послідовність."""

from collections.abc import Sequence
from typing import overload


class Countdown(Sequence[int]):
    """Послідовність n, n-1, ..., 0.

    Реалізовано лише __len__ та __getitem__; обхід, in, index, count
    і reversed надає базовий клас Sequence.
    """

    def __init__(self, n: int) -> None:
        """Створити відлік від невід'ємного цілого n."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n має бути цілим числом")
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self._values = range(n, -1, -1)

    def __len__(self) -> int:
        """Повернути кількість елементів."""
        return len(self._values)

    @overload
    def __getitem__(self, index: int) -> int: ...

    @overload
    def __getitem__(self, index: slice) -> list[int]: ...

    def __getitem__(self, index: int | slice) -> int | list[int]:
        """Повернути елемент або зріз.

        Некоректний тип індексу — TypeError, вихід за межі — IndexError.
        """
        if isinstance(index, slice):
            return list(self._values[index])
        return self._values[index]
