"""Абстрактний квиток (задача 12.6)."""

from abc import ABC, abstractmethod


class Ticket(ABC):
    """Базовий квиток.

    GRASP: Polymorphism. Кожен тип квитка сам визначає свою ціну, тому
    клієнтському коду не потрібні перевірки типу.
    """

    @abstractmethod
    def price(self, base: float) -> float:
        """Повернути ціну квитка за базовою ціною."""
