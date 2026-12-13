"""Абстракція знижки."""

from abc import ABC, abstractmethod

from project.validation import require_number


class Discount(ABC):
    """Стратегія знижки."""

    @property
    @abstractmethod
    def rate(self) -> float:
        """Частка знижки від 0 до 1."""

    def apply(self, amount: float) -> float:
        """Повертає суму після знижки."""
        require_number(amount, "amount", 0)
        return round(amount * (1 - self.rate), 2)
