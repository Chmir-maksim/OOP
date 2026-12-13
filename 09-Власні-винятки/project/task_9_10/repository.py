"""Шар доступу до даних."""

from project.task_9_10.errors import NotFoundError


class Repository:
    """Сховище імен користувачів за ідентифікатором."""

    def __init__(self, records: dict[int, str] | None = None) -> None:
        """Створити сховище з копією початкових записів."""
        self._records: dict[int, str] = dict(records or {})

    def get(self, id: int) -> str:
        """Повернути запис або кинути NotFoundError."""
        try:
            return self._records[id]
        except KeyError as error:
            raise NotFoundError(id) from error
