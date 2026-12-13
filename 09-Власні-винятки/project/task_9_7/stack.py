"""Стек із передумовою на pop."""

from typing import Generic, TypeVar

from project.task_9_7.contracts import requires

T = TypeVar("T")


class Stack(Generic[T]):
    """Стек (останнім зайшов - першим вийшов)."""

    def __init__(self) -> None:
        """Створити порожній стек."""
        self._items: list[T] = []

    def __len__(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def push(self, item: T) -> None:
        """Покласти елемент на вершину."""
        self._items.append(item)

    @requires(lambda self: len(self) > 0, "стек порожній")
    def pop(self) -> T:
        """Зняти та повернути верхній елемент."""
        return self._items.pop()
