"""Функції для роботи зі списком завдань."""

from collections.abc import Iterable

from project.task_10_8.enums import Status
from project.task_10_8.task import Task


def by_status(tasks: Iterable[Task], status: Status) -> list[Task]:
    """Завдання із заданим статусом у початковому порядку."""
    if not isinstance(status, Status):
        raise TypeError("status має бути Status")
    return [task for task in tasks if task.status is status]


def next_task(tasks: Iterable[Task]) -> Task | None:
    """Незавершене завдання з найвищим пріоритетом.

    За однакового пріоритету - перше за порядком; якщо таких немає - None.
    """
    pending = (task for task in tasks if task.status is not Status.done)
    return max(pending, key=lambda task: task.priority, default=None)
