"""Задача 1.7: стек цілих чисел."""
from typing import Optional


class Stack:
    """Стек цілих чисел (LIFO)."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, x: int) -> None:
        """Додає ціле число на вершину."""
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError("стек зберігає лише цілі числа")
        self._items.append(x)

    def pop(self) -> Optional[int]:
        """Знімає верхній елемент; None, якщо стек порожній."""
        return self._items.pop() if self._items else None

    def peek(self) -> Optional[int]:
        """Верхній елемент без видалення; None, якщо порожньо."""
        return self._items[-1] if self._items else None

    def size(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Чи порожній стек."""
        return not self._items
