"""Логер у список."""

from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class ListLogger(Logger):
    """Зберігає повідомлення у власному списку."""

    def __init__(self) -> None:
        """Створити порожній журнал."""
        self._records: list[tuple[LogLevel, str]] = []

    @property
    def records(self) -> list[tuple[LogLevel, str]]:
        """Повернути копію записів."""
        return list(self._records)

    def log(self, level: LogLevel, msg: str) -> None:
        """Додати запис до списку."""
        self._validate(level, msg)
        self._records.append((level, msg))
