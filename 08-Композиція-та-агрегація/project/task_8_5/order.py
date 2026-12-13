"""Замовлення."""

from project.task_8_5.order_line import OrderLine
from project.task_8_5.product import Product


class Order:
    """Замовлення (зв'язок з OrderLine: композиція)."""

    def __init__(self) -> None:
        """Створити порожнє замовлення."""
        self._lines: dict[Product, OrderLine] = {}

    def add(self, product: Product, qty: int) -> None:
        """Додати товар; однакові товари об'єднуються в один рядок."""
        new_line = OrderLine(product, qty)  # перевірка даних до зміни стану
        if product in self._lines:
            new_line = OrderLine(product, self._lines[product].qty + qty)
        self._lines[product] = new_line

    def total(self) -> float:
        """Загальна сума замовлення."""
        return round(sum(line.subtotal() for line in self._lines.values()), 2)

    def lines(self) -> tuple[OrderLine, ...]:
        """Кортеж незмінних рядків."""
        return tuple(self._lines.values())
