"""Задача 4.10: мультимножина (Bag)."""
from __future__ import annotations

from collections import Counter
from typing import Hashable, Iterable, Iterator


class Bag:
    """Мультимножина: кожен елемент має кількість входжень."""

    def __init__(self, items: Iterable[Hashable] | None = None) -> None:
        self._counts: Counter = Counter()
        if items is not None:
            if isinstance(items, (int, float)):
                raise TypeError("Очікується ітерований об'єкт")
            for item in items:
                try:
                    hash(item)
                except TypeError:
                    raise TypeError("Елементи мають бути хешованими") from None
                self._counts[item] += 1

    def __str__(self) -> str:
        return "Bag{" + ", ".join(f"{k!r}: {v}" for k, v in self._counts.items()) + "}"

    def __repr__(self) -> str:
        return f"Bag({list(self)!r})"

    def __getitem__(self, item: Hashable) -> int:
        return self._counts.get(item, 0)

    def __setitem__(self, item: Hashable, n: int) -> None:
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("Кількість має бути цілою")
        if n < 0:
            raise ValueError("Кількість не може бути від'ємною")
        if n == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = n

    def __len__(self) -> int:
        return sum(self._counts.values())

    def __contains__(self, item: object) -> bool:
        return self._counts.get(item, 0) > 0

    def __iter__(self) -> Iterator[Hashable]:
        return iter(self._counts.elements())

    def __add__(self, other: object) -> Bag:
        if not isinstance(other, Bag):
            return NotImplemented
        result = Bag()
        result._counts = self._counts + other._counts
        return result

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    __hash__ = None  # змінюваний об'єкт
