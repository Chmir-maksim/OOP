"""Рівні журналювання."""

from enum import Enum


class LogLevel(Enum):
    """Допустимі рівні повідомлень."""

    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
