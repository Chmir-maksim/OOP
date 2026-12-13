"""Стек з лічильником викликів."""

from project.task_5_9.stack import Stack


class CountingStack(Stack):
    """Стек, що рахує всі виклики push, зокрема невдалі."""

    def __init__(self) -> None:
        """Викликати конструктор Stack та обнулити лічильник."""
        super().__init__()
        self.push_count: int = 0

    def push(self, item: object) -> None:
        """Порахувати виклик і додати елемент."""
        self.push_count += 1
        super().push(item)
