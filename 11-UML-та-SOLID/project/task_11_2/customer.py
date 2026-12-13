"""Покупець."""

from project.task_11_2.order import Order
from project.validation import require_text


class Customer:
    """Покупець зі списком замовлень."""

    def __init__(self, name: str) -> None:
        """Створює покупця без замовлень."""
        self.name = require_text(name, "name")
        self.orders: list[Order] = []
