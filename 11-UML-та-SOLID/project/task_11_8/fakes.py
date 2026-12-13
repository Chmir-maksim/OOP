"""Фейки для тестів і демонстрації."""

from project.task_11_8.abstractions import Notifier, OrderRepository
from project.task_11_8.order import Order


class InMemoryRepository(OrderRepository):
    """Сховище в пам'яті."""

    def __init__(self) -> None:
        """Створює порожнє сховище."""
        self.orders: dict[str, Order] = {}

    def save(self, order: Order) -> None:
        """Зберігає замовлення."""
        self.orders[order.order_id] = order

    def get(self, order_id: str) -> Order | None:
        """Повертає замовлення або None."""
        return self.orders.get(order_id)


class FakeNotifier(Notifier):
    """Запам'ятовує надіслані повідомлення."""

    def __init__(self) -> None:
        """Створює порожній список."""
        self.sent: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Записує повідомлення."""
        self.sent.append((recipient, message))
