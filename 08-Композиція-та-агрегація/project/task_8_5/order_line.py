"""Рядок замовлення."""

from dataclasses import dataclass

from project.task_8_5.product import Product


@dataclass(frozen=True)
class OrderLine:
    """Незмінний рядок — частина Order (композиція; з Product: агрегація)."""

    product: Product
    qty: int

    def __post_init__(self) -> None:
        """Перевірити товар і кількість."""
        if not isinstance(self.product, Product):
            raise TypeError("Очікується Product")
        if isinstance(self.qty, bool) or not isinstance(self.qty, int):
            raise TypeError("Кількість має бути цілим числом")
        if self.qty <= 0:
            raise ValueError("Кількість має бути додатною")

    def subtotal(self) -> float:
        """Вартість рядка."""
        return self.product.price * self.qty
