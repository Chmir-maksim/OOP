"""Грошова сума (задача 12.9)."""

from __future__ import annotations

from dataclasses import dataclass

from project.task_12_9.rate_provider import RateProvider


@dataclass(frozen=True)
class Money:
    """Незмінна сума у певній валюті.

    GRASP: Protected Variations. Залежить лише від інтерфейсу RateProvider,
    а не від конкретного джерела курсів.
    """

    amount: float
    currency: str

    def convert(self, to: str, provider: RateProvider) -> Money:
        """Повернути нову суму у валюті `to` (2 знаки після коми)."""
        rate = provider.rate(self.currency, to)
        return Money(round(self.amount * rate, 2), to)
