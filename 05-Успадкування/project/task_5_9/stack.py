"""Базовий стек."""


class Stack:
    """Стек LIFO. None не зберігається."""

    def __init__(self) -> None:
        """Створити порожній стек."""
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Покласти елемент на вершину."""
        if item is None:
            raise ValueError("None не можна додати в стек")
        self._items.append(item)

    def pop(self) -> object:
        """Зняти та повернути верхній елемент."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items.pop()

    def peek(self) -> object:
        """Повернути верхній елемент, не знімаючи."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Перевірити, чи стек порожній."""
        return not self._items

    def __len__(self) -> int:
        """Повернути кількість елементів."""
        return len(self._items)
