"""Інтерфейс репозиторію."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class Repository(ABC, Generic[T]):
    """Абстрактне сховище сутностей з цілим id."""

    @abstractmethod
    def add(self, entity: T) -> None:
        """Додати сутність; ValueError, якщо id зайнятий."""

    @abstractmethod
    def get(self, id: int) -> T:
        """Повернути сутність; KeyError, якщо її немає."""

    @abstractmethod
    def all(self) -> list[T]:
        """Повернути всі сутності."""

    @abstractmethod
    def remove(self, id: int) -> None:
        """Видалити сутність; KeyError, якщо її немає."""
