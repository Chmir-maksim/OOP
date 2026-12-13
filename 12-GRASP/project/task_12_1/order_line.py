"""Рядок замовлення (задача 12.1)."""

from project.task_12_1.product import Product


class OrderLine:
    """Рядок замовлення: товар та його кількість.

    GRASP: Information Expert. Рядок знає товар і кількість, тому саме він
    обчислює проміжну суму.
    """

    def __init__(self, product: Product, qty: int) -> None:
        """Створити рядок; кількість менша за 1 -> ValueError."""
        if qty < 1:
            raise ValueError("Кількість має бути не меншою за 1")
        self._product = product
        self._qty = qty

    def subtotal(self) -> float:
        """Повернути вартість рядка без знижки."""
        return self._product.cost_for(self._qty)
