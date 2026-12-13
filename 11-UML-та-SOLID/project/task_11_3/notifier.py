"""Абстракція сповіщення."""

from abc import ABC, abstractmethod


class Notifier(ABC):
    """Відправник повідомлень."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Надсилає повідомлення."""
