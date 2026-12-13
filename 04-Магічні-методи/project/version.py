"""Задача 4.8: версія програмного забезпечення."""
from __future__ import annotations

from functools import total_ordering


@total_ordering
class Version:
    """Версія виду "1.2.10"; порівнюється за числовими компонентами."""

    def __init__(self, text: str) -> None:
        if not isinstance(text, str):
            raise TypeError("Версія має бути рядком")
        parts = text.strip().split(".")
        if not all(p.isascii() and p.isdigit() for p in parts):
            raise ValueError(f"Некоректна версія: {text!r}")
        self._parts = tuple(int(p) for p in parts)

    @property
    def parts(self) -> tuple[int, ...]:
        return self._parts

    def _key(self) -> tuple[int, ...]:
        """Ключ без кінцевих нулів: 1.2 == 1.2.0."""
        p = list(self._parts)
        while len(p) > 1 and p[-1] == 0:
            p.pop()
        return tuple(p)

    def __str__(self) -> str:
        return ".".join(map(str, self._parts))

    def __repr__(self) -> str:
        return f"Version('{self}')"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() == other._key()

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() < other._key()

    def __hash__(self) -> int:
        return hash(self._key())
