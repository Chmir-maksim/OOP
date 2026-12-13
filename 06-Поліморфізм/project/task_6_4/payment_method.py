"""Базовий платіжний метод."""

import math
from abc import ABC, abstractmethod
from numbers import Real


class PaymentMethod(ABC):
    """Спільний інтерфейс платіжних методів."""

    def pay(self, amount: float) -> tuple[float, float]:
        """Повернути (списано, комісія); списано = сума + комісія."""
        if isinstance(amount, bool) or not isinstance(amount, Real):
            raise TypeError("Сума має бути числом")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Сума має бути додатним скінченним числом")
        fee = round(self._fee(float(amount)), 2)
        return round(amount + fee, 2), fee

    @abstractmethod
    def _fee(self, amount: float) -> float:
        """Обчислити комісію за суму."""
