"""Оформлення замовлення."""

from project.task_11_3.notifier import Notifier
from project.task_11_3.order import Order
from project.task_11_3.payment_gateway import PaymentGateway
from project.task_11_3.repository import Repository
from project.validation import require_instance


class OrderService:
    """Зберігає замовлення, проводить оплату та реагує на результат."""

    def __init__(self, repository: Repository, gateway: PaymentGateway, notifier: Notifier) -> None:
        """Отримує залежності ззовні."""
        self._repository = require_instance(repository, Repository, "repository")
        self._gateway = require_instance(gateway, PaymentGateway, "gateway")
        self._notifier = require_instance(notifier, Notifier, "notifier")

    def place(self, order: Order) -> bool:
        """Оформлює замовлення; повертає True, якщо оплата пройшла."""
        require_instance(order, Order, "order")
        self._repository.save(order)
        if self._gateway.charge(order.total):
            self._notifier.send(order.email, f"Замовлення {order.order_id} оплачено")
            return True
        self._repository.cancel(order)
        return False
