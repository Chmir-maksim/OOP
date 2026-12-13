"""Стек обмеженого розміру."""

from project.task_5_9.stack import Stack
from project.task_5_9.stack_overflow_error import StackOverflowError


class LimitedStack(Stack):
    """Стек, що вміщує не більше max_size елементів."""

    def __init__(self, max_size: int) -> None:
        """Викликати конструктор Stack та зберегти межу (0 дозволено)."""
        super().__init__()
        if isinstance(max_size, bool) or not isinstance(max_size, int):
            raise TypeError("max_size має бути цілим числом")
        if max_size < 0:
            raise ValueError("max_size не може бути від'ємним")
        self.max_size: int = max_size

    def push(self, item: object) -> None:
        """Додати елемент або кинути StackOverflowError."""
        if len(self) >= self.max_size:
            raise StackOverflowError(self.max_size)
        super().push(item)
