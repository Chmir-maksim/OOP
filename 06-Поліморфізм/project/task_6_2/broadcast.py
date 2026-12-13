"""Розсилка через усі канали."""

from collections.abc import Iterable

from project.task_6_2.notifier import Notifier


def broadcast(notifiers: Iterable[Notifier], to: str, text: str) -> list[str]:
    """Надіслати текст кожним сповіщувачем і повернути повідомлення.

    Склад списку перевіряється до першого надсилання.
    """
    items = list(notifiers)
    if not all(isinstance(item, Notifier) for item in items):
        raise TypeError("Усі елементи мають бути сповіщувачами")
    return [item.send(to, text) for item in items]
