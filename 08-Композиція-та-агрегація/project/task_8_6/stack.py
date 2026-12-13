"""Стек на основі списку."""

from collections.abc import Iterable
from typing import Generic, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """Стек (зв'язок зі списком: композиція та делегування, не успадкування)."""

    __slots__ = ("_items",)

    def __init__(self, items: Iterable[T] = ()) -> None:
        """Створити власний список із копією переданих елементів."""
        self._items: list[T] = list(items)

    def push(self, item: T) -> None:
        """Покласти елемент на вершину."""
        self._items.append(item)

    def pop(self) -> T:
        """Зняти верхній елемент; RuntimeError, якщо стек порожній."""
        self._ensure_not_empty()
        return self._items.pop()

    def peek(self) -> T:
        """Показати верхній елемент; RuntimeError, якщо стек порожній."""
        self._ensure_not_empty()
        return self._items[-1]

    def size(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def _ensure_not_empty(self) -> None:
        """Перевірити, що стек не порожній."""
        if not self._items:
            raise RuntimeError("Стек порожній")
