"""Замовлення."""

from typing import TYPE_CHECKING

from project.task_11_2.order_line import OrderLine
from project.task_11_2.payment import Payment
from project.task_11_2.product import Product
from project.validation import require_instance

if TYPE_CHECKING:
    from project.task_11_2.customer import Customer


class Order:
    """Замовлення покупця; саме створює свої рядки (композиція)."""

    def __init__(self, customer: "Customer") -> None:
        """Створює замовлення та додає його в список покупця."""
        from project.task_11_2.customer import Customer

        self.customer = require_instance(customer, Customer, "customer")
        self._lines: list[OrderLine] = []
        self._paid = False
        customer.orders.append(self)

    def add(self, product: Product, qty: int) -> None:
        """Додає товар до неоплаченого замовлення."""
        if self._paid:
            raise ValueError("Замовлення вже оплачене")
        self._lines.append(OrderLine(product, qty))

    def total(self) -> float:
        """Загальна сума замовлення."""
        return sum(line.cost() for line in self._lines)

    def pay(self, payment: Payment) -> str:
        """Оплачує замовлення переданим способом."""
        require_instance(payment, Payment, "payment")
        if self._paid:
            raise ValueError("Замовлення вже оплачене")
        if not self._lines:
            raise ValueError("Замовлення порожнє")
        receipt = payment.charge(self.total())
        self._paid = True
        return receipt
