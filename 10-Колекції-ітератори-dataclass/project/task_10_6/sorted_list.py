"""Завжди відсортована колекція."""

from bisect import bisect_left, insort
from collections.abc import Iterable, Iterator
from typing import Any


class SortedList:
    """Список, елементи якого завжди впорядковані за зростанням."""

    def __init__(self, items: Iterable[Any] = ()) -> None:
        """Створити колекцію з довільної послідовності."""
        self._items: list[Any] = []
        for item in items:
            self.add(item)

    def add(self, value: Any) -> None:
        """Додати елемент, зберігаючи порядок."""
        if value != value:  # NaN не має порядку і зламав би пошук
            raise ValueError("NaN не можна додати")
        try:
            value < value
        except TypeError:
            raise TypeError("Елемент не можна впорядкувати") from None
        insort(self._items, value)

    def remove(self, value: Any) -> None:
        """Видалити одне входження елемента або підняти ValueError."""
        index = self._find(value)
        if index is None:
            raise ValueError(f"Немає елемента {value!r}")
        del self._items[index]

    def _find(self, value: Any) -> int | None:
        """Двійковий пошук: позиція елемента або None."""
        try:
            index = bisect_left(self._items, value)
        except TypeError:  # значення іншого типу в колекції бути не може
            return None
        if index < len(self._items) and self._items[index] == value:
            return index
        return None

    def __contains__(self, value: object) -> bool:
        """Перевірити наявність елемента за O(log n)."""
        return self._find(value) is not None

    def __len__(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def __getitem__(self, index: int | slice) -> Any:
        """Елемент за індексом; зріз повертається новим списком."""
        return self._items[index]

    def __iter__(self) -> Iterator[Any]:
        """Обхід у порядку зростання."""
        yield from self._items

    def __repr__(self) -> str:
        """Подання колекції."""
        return f"SortedList({self._items!r})"
