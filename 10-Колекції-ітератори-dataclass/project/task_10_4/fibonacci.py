"""Одноразовий ітератор чисел Фібоначчі."""


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі. Після обходу вичерпаний."""

    def __init__(self, n: int) -> None:
        """Запам'ятати кількість чисел (ціле, не менше нуля)."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n має бути цілим числом")
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self._remaining = n
        self._current = 0
        self._next = 1

    def __iter__(self) -> "Fibonacci":
        """Ітератор повертає сам себе."""
        return self

    def __next__(self) -> int:
        """Повернути наступне число або завершити обхід."""
        if self._remaining == 0:
            raise StopIteration
        self._remaining -= 1
        value = self._current
        self._current, self._next = self._next, self._current + self._next
        return value
