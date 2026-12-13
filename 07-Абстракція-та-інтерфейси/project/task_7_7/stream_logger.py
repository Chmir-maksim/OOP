"""Логер у текстовий потік."""

from typing import TextIO

from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class StreamLogger(Logger):
    """Пише повідомлення у переданий потік."""

    def __init__(self, stream: TextIO) -> None:
        """Створити логер для потоку з методом write()."""
        if not callable(getattr(stream, "write", None)):
            raise TypeError("Потік повинен мати метод write()")
        self._stream = stream

    def log(self, level: LogLevel, msg: str) -> None:
        """Записати рядок «[РІВЕНЬ] повідомлення»."""
        self._validate(level, msg)
        self._stream.write(f"[{level.value}] {msg}\n")
