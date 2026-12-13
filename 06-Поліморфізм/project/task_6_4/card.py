"""Оплата карткою."""

from project.task_6_4.payment_method import PaymentMethod


class Card(PaymentMethod):
    """Картка: комісія 1.5 %."""

    def _fee(self, amount: float) -> float:
        """1.5 % від суми."""
        return amount * 0.015
