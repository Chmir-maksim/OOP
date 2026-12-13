"""Параметрично поліморфна функція largest()."""

from collections.abc import Callable, Iterable
from typing import Any


def largest[T](items: Iterable[T], key: Callable[[T], Any] | None = None) -> T:
    """Найбільший елемент за природним порядком або за key.

    ValueError для порожнього набору; TypeError для непорівнюваних
    елементів чи некоректного key.
    """
    if key is not None and not callable(key):
        raise TypeError("key має бути функцією")
    values = list(items)
    if not values:
        raise ValueError("Набір порожній")
    return max(values, key=key)
