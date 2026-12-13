"""Способи оплати."""

from abc import ABC, abstractmethod

from project.validation import require_number


class Payment(ABC):
    """Абстрактний спосіб оплати."""

    @abstractmethod
    def charge(self, amount: float) -> str:
        """Списує суму та повертає квитанцію."""


class CardPayment(Payment):
    """Оплата карткою."""

    def charge(self, amount: float) -> str:
        """Списує суму з картки."""
        require_number(amount, "amount", 0)
        return f"Картка: {amount:.2f}"


class CashPayment(Payment):
    """Оплата готівкою."""

    def charge(self, amount: float) -> str:
        """Приймає готівку."""
        require_number(amount, "amount", 0)
        return f"Готівка: {amount:.2f}"
