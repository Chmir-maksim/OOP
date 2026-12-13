"""Багаторазово ітерований зворотний відлік."""

from collections.abc import Iterator


class Countdown:
    """Відлік від n до 1. Кожен обхід починається спочатку."""

    def __init__(self, n: int) -> None:
        """Запам'ятати початок відліку (ціле, не менше нуля)."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n має бути цілим числом")
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self._start = n

    def __iter__(self) -> Iterator[int]:
        """Створити новий незалежний обхід."""
        yield from range(self._start, 0, -1)
