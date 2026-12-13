"""Тести задачі 8.5."""

from dataclasses import FrozenInstanceError

import pytest

from project.task_8_5.order import Order
from project.task_8_5.product import Product


def test_merge_and_total() -> None:
    """Однакові товари об'єднуються, різні — ні."""
    order = Order()
    order.add(Product("Чай", 10), 2)
    order.add(Product("Кава", 25.5), 1)
    order.add(Product("Чай", 10), 3)
    assert [line.qty for line in order.lines()] == [5, 1]
    assert order.total() == 75.5


def test_empty_order() -> None:
    """Порожнє замовлення."""
    assert Order().lines() == () and Order().total() == 0


@pytest.mark.parametrize(
    "qty, error", [(0, ValueError), (-2, ValueError), (1.5, TypeError), (True, TypeError)]
)
def test_invalid_qty_keeps_state(qty: object, error: type[Exception]) -> None:
    """Некоректна кількість не змінює наявний рядок."""
    order, tea = Order(), Product("Чай", 10)
    order.add(tea, 1)
    with pytest.raises(error):
        order.add(tea, qty)
    assert order.lines()[0].qty == 1


def test_read_only_lines_and_invalid_product() -> None:
    """Рядки незмінні; некоректний товар відхиляється."""
    order = Order()
    order.add(Product("Чай", 10), 1)
    snapshot = order.lines()
    assert isinstance(snapshot, tuple)
    with pytest.raises(FrozenInstanceError):
        snapshot[0].qty = 100
    order.add(Product("Чай", 10), 1)
    assert snapshot[0].qty == 1 and order.lines()[0].qty == 2
    with pytest.raises(TypeError):
        order.add("Чай", 1)
    with pytest.raises(ValueError):
        Product("Чай", -1)
