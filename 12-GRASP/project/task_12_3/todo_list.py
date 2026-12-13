"""Модель списку справ (задача 12.3). Нічого не знає про UI."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class TodoItem:
    """Одна справа.

    GRASP: High Cohesion. Клас лише зберігає дані про одну справу.
    """

    text: str
    done: bool = False


class TodoList:
    """Список справ.

    GRASP: Information Expert. Список володіє справами, тому сам додає їх і
    позначає виконаними; про команди та інтерфейс він не знає (Low Coupling).
    """

    def __init__(self) -> None:
        """Створити порожній список."""
        self._items: list[TodoItem] = []

    def add(self, text: str) -> int:
        """Додати справу та повернути її номер; порожній текст -> ValueError."""
        if not text.strip():
            raise ValueError("Текст справи не може бути порожнім")
        self._items.append(TodoItem(text.strip()))
        return len(self._items)

    def complete(self, number: int) -> None:
        """Позначити справу виконаною (нумерація з 1); інакше ValueError."""
        if not 1 <= number <= len(self._items):
            raise ValueError(f"Немає справи з номером {number}")
        self._items[number - 1] = replace(self._items[number - 1], done=True)

    def items(self) -> tuple[TodoItem, ...]:
        """Повернути незмінний знімок списку."""
        return tuple(self._items)
