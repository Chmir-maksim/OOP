"""Бінарне дерево пошуку."""

from collections.abc import Iterable, Iterator
from typing import Any

from project.task_10_7.node import Node


class BST:
    """Дерево пошуку без дублікатів і без балансування.

    Обхід рекурсивний (yield from), тому для виродженого дерева заввишки
    близько 1000 вузлів буде перевищено ліміт рекурсії Python.
    """

    def __init__(self, values: Iterable[Any] = ()) -> None:
        """Створити дерево та вставити початкові значення."""
        self._root: Node | None = None
        self._size = 0
        for value in values:
            self.insert(value)

    def insert(self, value: Any) -> bool:
        """Вставити значення. Повернути False, якщо воно вже є."""
        if value != value:
            raise ValueError("NaN не можна вставити")
        try:
            value < value
        except TypeError:
            raise TypeError("Значення не можна впорядкувати") from None
        if self._root is None:
            self._root = Node(value)
            self._size = 1
            return True
        node = self._root
        while value != node.value:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(value))
                self._size += 1
                return True
            node = child
        return False

    def __contains__(self, value: object) -> bool:
        """Перевірити наявність значення."""
        node = self._root
        try:
            while node is not None:
                if value == node.value:
                    return True
                node = node.left if value < node.value else node.right
        except TypeError:  # значення іншого типу в дереві бути не може
            return False
        return False

    def __len__(self) -> int:
        """Кількість значень."""
        return self._size

    def height(self) -> int:
        """Кількість рівнів дерева (порожнє - 0)."""
        height = 0
        level = [self._root] if self._root else []
        while level:
            height += 1
            level = [
                child
                for node in level
                for child in (node.left, node.right)
                if child is not None
            ]
        return height

    def __iter__(self) -> Iterator[Any]:
        """Обхід зліва направо, тобто за зростанням."""
        yield from self._inorder(self._root)

    def _inorder(self, node: Node | None) -> Iterator[Any]:
        """Рекурсивний генератор: ліве піддерево, вузол, праве."""
        if node is None:
            return
        yield from self._inorder(node.left)
        yield node.value
        yield from self._inorder(node.right)

    def min(self) -> Any:
        """Найменше значення."""
        node = self._require_root()
        while node.left is not None:
            node = node.left
        return node.value

    def max(self) -> Any:
        """Найбільше значення."""
        node = self._require_root()
        while node.right is not None:
            node = node.right
        return node.value

    def _require_root(self) -> Node:
        """Повернути корінь або підняти ValueError для порожнього дерева."""
        if self._root is None:
            raise ValueError("Дерево порожнє")
        return self._root
