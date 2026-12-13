"""Інтерфейс плагіна."""

from abc import ABC, abstractmethod


class Plugin(ABC):
    """Абстрактний обробник тексту."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Унікальна назва плагіна."""

    @abstractmethod
    def run(self, data: str) -> str:
        """Обробити дані та повернути результат."""

    @staticmethod
    def _check(data: str) -> None:
        """Перевірити, що дані є рядком."""
        if not isinstance(data, str):
            raise TypeError("Дані мають бути рядком")
