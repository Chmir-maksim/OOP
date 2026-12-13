"""Повторний виклик нестабільних функцій."""

from collections.abc import Callable
from typing import TypeVar

from project.task_9_4.errors import RetryError

T = TypeVar("T")


def retry(
    fn: Callable[[], T],
    attempts: int,
    exceptions: type[BaseException] | tuple[type[BaseException], ...] = Exception,
) -> T:
    """Викликати fn до першого успіху, не більше attempts разів.

    Повторюються лише помилки типів exceptions, інші летять далі одразу.
    Після вичерпання спроб кидає RetryError зі списком помилок.
    """
    if attempts < 1:
        raise ValueError("attempts має бути не меншим за 1")

    errors: list[BaseException] = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)
    raise RetryError(errors) from errors[-1]
