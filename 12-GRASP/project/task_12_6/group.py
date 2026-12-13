"""Груповий квиток (задача 12.6). Додано без змін у total()."""

from project.task_12_6.ticket import Ticket


class Group(Ticket):
    """Груповий квиток на кілька осіб зі знижкою 10 %.

    GRASP: Polymorphism. Новий варіант поведінки додається новим підкласом,
    а наявний код не змінюється.
    """

    def __init__(self, size: int) -> None:
        """Створити квиток на `size` осіб; менше 1 -> ValueError."""
        if size < 1:
            raise ValueError("У групі має бути щонайменше 1 особа")
        self._size = size

    def price(self, base: float) -> float:
        """Повернути ціну за всю групу зі знижкою 10 %."""
        return base * self._size * 0.9
