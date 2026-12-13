"""Інтерфейс запису."""

from abc import ABC, abstractmethod


class Writable(ABC):
    """Приймач тексту."""

    @abstractmethod
    def write(self, text: str) -> None:
        """Записати текст."""
