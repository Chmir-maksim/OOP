"""Правила ціноутворення (задача 12.10)."""

from abc import ABC, abstractmethod


class PriceRule(ABC):
    """Правило обчислення ціни місця.

    GRASP: Polymorphism. Різні категорії місць рахують ціну по-своєму.
    """

    @abstractmethod
    def apply(self, base: float) -> float:
        """Повернути ціну місця за базовою ціною сеансу."""


class Standard(PriceRule):
    """Звичайне місце.

    GRASP: Polymorphism. Реалізація без надбавки.
    """

    def apply(self, base: float) -> float:
        """Повернути базову ціну."""
        return base


class Vip(PriceRule):
    """VIP-місце.

    GRASP: Polymorphism. Реалізація з надбавкою 50 %.
    """

    def apply(self, base: float) -> float:
        """Повернути ціну з надбавкою 50 %."""
        return round(base * 1.5, 2)
