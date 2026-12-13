"""Проста база даних у пам'яті."""

from typing import Any


class Database:
    """Сховище пар ключ-значення."""

    def __init__(self, data: dict[str, Any] | None = None) -> None:
        """Створити базу з копією початкових даних."""
        self.data: dict[str, Any] = dict(data or {})
