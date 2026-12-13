"""Рядок замовлення."""

from project.task_11_2.product import Product
from project.validation import require_instance


class OrderLine:
    """Товар і його кількість."""

    def __init__(self, product: Product, qty: int) -> None:
        """Створює рядок замовлення з додатною цілою кількістю."""
        self.product = require_instance(product, Product, "product")
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("qty: очікується ціле число")
        if qty <= 0:
            raise ValueError("qty: кількість має бути додатною")
        self.qty = qty

    def cost(self) -> float:
        """Вартість рядка."""
        return self.product.price * self.qty
