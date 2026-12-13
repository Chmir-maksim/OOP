"""Пакетна обробка з накопиченням помилок."""

from collections.abc import Callable, Iterable
from typing import TypeVar

from project.task_9_10.errors import BatchError

T = TypeVar("T")
R = TypeVar("R")


def process_all(items: Iterable[T], fn: Callable[[T], R]) -> list[R]:
    """Обробити всі елементи; якщо були помилки, кинути BatchError у кінці."""
    results: list[R] = []
    errors: list[Exception] = []
    failed: list[object] = []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)
            failed.append(item)
    if errors:
        raise BatchError(errors, failed)
    return results
