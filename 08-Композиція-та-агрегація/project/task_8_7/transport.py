"""Інтерфейс транспорту повідомлень."""

from abc import ABC, abstractmethod


class Transport(ABC):
    """Абстракція доставки (залежність, яку впроваджують у Notifier)."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Надіслати повідомлення отримувачу."""

    @staticmethod
    def _check(recipient: str, message: str) -> None:
        """Перевірити отримувача та текст."""
        if not isinstance(recipient, str) or not isinstance(message, str):
            raise TypeError("Отримувач і повідомлення мають бути рядками")
        if not recipient.strip() or not message.strip():
            raise ValueError("Отримувач і повідомлення не можуть бути порожніми")
        if "\n" in recipient or "\r" in recipient:
            raise ValueError("Отримувач не може містити перенесення рядка")
