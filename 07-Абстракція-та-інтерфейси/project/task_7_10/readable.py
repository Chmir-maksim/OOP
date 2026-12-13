"""Інтерфейс читання."""

from abc import ABC, abstractmethod


class Readable(ABC):
    """Джерело тексту."""

    @abstractmethod
    def read(self) -> str:
        """Повернути весь вміст."""
