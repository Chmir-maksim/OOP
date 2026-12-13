"""Інтерфейс сховища «ключ → значення»."""

from abc import ABC, abstractmethod
from typing import Any


class Storage(ABC):
    """Абстрактне сховище даних."""

    @abstractmethod
    def save(self, key: str, value: Any) -> None:
        """Зберегти значення за ключем (із перезаписом)."""

    @abstractmethod
    def load(self, key: str) -> Any:
        """Повернути значення; KeyError, якщо ключа немає."""

    @abstractmethod
    def delete(self, key: str) -> None:
        """Видалити ключ; KeyError, якщо ключа немає."""

    @abstractmethod
    def keys(self) -> list[str]:
        """Повернути список ключів."""
