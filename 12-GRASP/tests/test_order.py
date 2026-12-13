"""Тести задачі 12.1."""

import pytest

from project.task_12_1.order import Order
from project.task_12_1.order_line import OrderLine
from project.task_12_1.product import Product


def test_subtotal_and_total_with_discount() -> None:
    """Сума рядків зі знижкою."""
    line = OrderLine(Product("Ручка", 15), 4)
    order = Order(10)
    order.add_line(line)
    order.add_line(OrderLine(Product("Зошит", 40), 1))
    assert line.subtotal() == 60
    assert order.total() == 90


@pytest.mark.parametrize("discount, expected", [(0, 100), (100, 0)])
def test_discount_bounds(discount: float, expected: float) -> None:
    """Граничні знижки."""
    order = Order(discount)
    order.add_line(OrderLine(Product("Товар", 100), 1))
    assert order.total() == expected


def test_empty_order() -> None:
    """Порожнє замовлення коштує 0."""
    assert Order(50).total() == 0


def test_invalid_data() -> None:
    """Некоректні дані відхиляються."""
    with pytest.raises(ValueError):
        Product("Товар", -1)
    with pytest.raises(ValueError):
        OrderLine(Product("Товар", 1), 0)
    with pytest.raises(ValueError):
        Order(101)
