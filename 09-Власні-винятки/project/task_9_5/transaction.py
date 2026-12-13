"""Транзакція з відкатом змін."""

import copy
from types import TracebackType
from typing import Any, Literal

from project.task_9_5.database import Database


class Transaction:
    """Менеджер контексту: відкочує зміни, якщо всередині стався виняток."""

    def __init__(self, db: Database) -> None:
        """Прив'язати транзакцію до бази."""
        self.db = db
        # Стек знімків дозволяє вкладати один і той самий об'єкт.
        self._snapshots: list[dict[str, Any]] = []

    def __enter__(self) -> Database:
        """Зробити глибоку копію даних і повернути базу."""
        self._snapshots.append(copy.deepcopy(self.db.data))
        return self.db

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> Literal[False]:
        """Відновити дані при помилці; виняток не гасити."""
        snapshot = self._snapshots.pop()
        if exc_type is not None:
            # Змінюємо той самий словник, щоб зовнішні посилання лишалися дійсними.
            self.db.data.clear()
            self.db.data.update(snapshot)
        return False
