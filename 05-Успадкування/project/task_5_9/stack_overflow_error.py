"""Виняток переповнення стека."""


class StackOverflowError(Exception):
    """Спроба додати елемент у заповнений стек."""

    def __init__(self, max_size: int) -> None:
        """Викликати конструктор Exception та зберегти розмір."""
        super().__init__(f"Стек переповнений (максимум {max_size})")
        self.max_size: int = max_size
