"""Абстракція платіжного шлюзу."""

from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    """Платіжний шлюз."""

    @abstractmethod
    def charge(self, amount: float) -> bool:
        """Повертає True при успіху та False при відмові."""
