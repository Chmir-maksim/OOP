"""Тести задачі 11.2."""

import pytest

from project.task_11_2.customer import Customer
from project.task_11_2.order import Order
from project.task_11_2.payment import CardPayment, CashPayment, Payment
from project.task_11_2.product import Product


def test_order_total_and_link():
    customer = Customer("Ірина")
    order = Order(customer)
    order.add(Product("Ручка", 10), 3)
    assert customer.orders == [order]
    assert order.pay(CardPayment()) == "Картка: 30.00"


def test_empty_order_cannot_be_paid():
    order = Order(Customer("Ірина"))
    assert order.total() == 0
    with pytest.raises(ValueError):
        order.pay(CashPayment())


@pytest.mark.parametrize("qty", [0, -1])
def test_invalid_quantity(qty):
    with pytest.raises(ValueError):
        Order(Customer("Ірина")).add(Product("Ручка", 10), qty)


def test_abstract_payment_and_double_pay():
    with pytest.raises(TypeError):
        Payment()
    order = Order(Customer("Ірина"))
    order.add(Product("Подарунок", 0), 1)
    order.pay(CashPayment())
    with pytest.raises(ValueError):
        order.pay(CashPayment())
