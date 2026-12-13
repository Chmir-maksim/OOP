"""Інтерфейс логера."""

from abc import ABC, abstractmethod

from project.task_7_7.log_level import LogLevel


class Logger(ABC):
    """Абстрактний приймач повідомлень журналу."""

    @staticmethod
    def _validate(level: LogLevel, msg: str) -> None:
        """Перевірити рівень та текст повідомлення."""
        if not isinstance(level, LogLevel):
            raise TypeError("level має бути LogLevel")
        if not isinstance(msg, str):
            raise TypeError("msg має бути рядком")
        if not msg.strip():
            raise ValueError("msg не може бути порожнім")

    @abstractmethod
    def log(self, level: LogLevel, msg: str) -> None:
        """Записати повідомлення."""
