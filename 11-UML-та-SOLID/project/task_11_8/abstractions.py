"""Абстракції, від яких залежить сервіс."""

from abc import ABC, abstractmethod

from project.task_11_8.order import Order


class OrderRepository(ABC):
    """Сховище замовлень."""

    @abstractmethod
    def save(self, order: Order) -> None:
        """Зберігає замовлення."""

    @abstractmethod
    def get(self, order_id: str) -> Order | None:
        """Шукає замовлення за ідентифікатором."""


class Notifier(ABC):
    """Відправник повідомлень."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Надсилає повідомлення."""
