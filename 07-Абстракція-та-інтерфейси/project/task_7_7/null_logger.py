"""Логер, що нічого не робить."""

from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class NullLogger(Logger):
    """Відкидає всі коректні повідомлення."""

    def log(self, level: LogLevel, msg: str) -> None:
        """Перевірити аргументи та проігнорувати повідомлення."""
        self._validate(level, msg)
