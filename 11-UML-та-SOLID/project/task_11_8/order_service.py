"""Сервіс замовлень."""

from project.task_11_8.abstractions import Notifier, OrderRepository
from project.task_11_8.order import Order
from project.validation import require_instance


class OrderService:
    """Оформлює замовлення, не знаючи про MySQL чи SMTP."""

    def __init__(self, repository: OrderRepository, notifier: Notifier) -> None:
        """Отримує залежності ззовні."""
        self._repository = require_instance(repository, OrderRepository, "repository")
        self._notifier = require_instance(notifier, Notifier, "notifier")

    def place(self, order: Order) -> None:
        """Зберігає нове замовлення та сповіщає клієнта."""
        require_instance(order, Order, "order")
        if self._repository.get(order.order_id) is not None:
            raise ValueError("Замовлення з таким ідентифікатором уже існує")
        self._repository.save(order)
        self._notifier.send(order.email, f"Замовлення {order.order_id} прийнято")
