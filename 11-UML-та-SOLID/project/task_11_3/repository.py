"""Абстракція сховища."""

from abc import ABC, abstractmethod

from project.task_11_3.order import Order


class Repository(ABC):
    """Сховище замовлень."""

    @abstractmethod
    def save(self, order: Order) -> None:
        """Зберігає замовлення."""

    @abstractmethod
    def cancel(self, order: Order) -> None:
        """Скасовує замовлення."""
