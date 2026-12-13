"""Вузькі інтерфейси пристроїв."""

from abc import ABC, abstractmethod


class Printer(ABC):
    """Уміє друкувати."""

    @abstractmethod
    def print(self, document: str) -> str:
        """Друкує документ."""


class Scanner(ABC):
    """Уміє сканувати."""

    @abstractmethod
    def scan(self, document: str) -> str:
        """Сканує документ."""


class FaxSender(ABC):
    """Уміє надсилати факс."""

    @abstractmethod
    def fax(self, document: str, number: str) -> str:
        """Надсилає документ на номер."""
