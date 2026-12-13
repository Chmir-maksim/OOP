"""Розрахунок ціни."""

from project.task_11_5.discount import Discount
from project.validation import require_instance


def price(discount: Discount, amount: float) -> float:
    """Ціна за обраною стратегією, без if/elif."""
    return require_instance(discount, Discount, "discount").apply(amount)
