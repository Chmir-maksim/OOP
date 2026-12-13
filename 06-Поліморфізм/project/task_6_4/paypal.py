"""Оплата через PayPal."""

from project.task_6_4.payment_method import PaymentMethod


class PayPal(PaymentMethod):
    """PayPal: комісія 3 % + 5 грн."""

    def _fee(self, amount: float) -> float:
        """3 % від суми плюс 5 грн."""
        return amount * 0.03 + 5
