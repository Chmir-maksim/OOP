"""Статуси та пріоритети завдань."""

from enum import Enum, IntEnum


class Status(Enum):
    """Стан виконання завдання."""

    todo = "todo"
    doing = "doing"
    done = "done"


class Priority(IntEnum):
    """Пріоритет: більше число - важливіше завдання."""

    low = 1
    medium = 2
    high = 3
