"""Оплата криптовалютою."""

from project.task_6_4.payment_method import PaymentMethod


class Crypto(PaymentMethod):
    """Криптовалюта: комісія 0.5 %."""

    def _fee(self, amount: float) -> float:
        """0.5 % від суми."""
        return amount * 0.005
