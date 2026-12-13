"""Тести задачі 11.8 на фейках."""

import pytest

from project.task_11_8.fakes import FakeNotifier, InMemoryRepository
from project.task_11_8.order import Order
from project.task_11_8.order_service import OrderService


def make_service() -> tuple[OrderService, InMemoryRepository, FakeNotifier]:
    """Сервіс із фейками."""
    repository, notifier = InMemoryRepository(), FakeNotifier()
    return OrderService(repository, notifier), repository, notifier


def test_place_saves_and_notifies():
    service, repository, notifier = make_service()
    order = Order("1", "a@example.com", 100)
    service.place(order)
    assert repository.get("1") == order
    assert notifier.sent == [("a@example.com", "Замовлення 1 прийнято")]


def test_duplicate_is_rejected():
    service, _, notifier = make_service()
    service.place(Order("1", "a@example.com", 0.01))
    with pytest.raises(ValueError):
        service.place(Order("1", "b@example.com", 5))
    assert len(notifier.sent) == 1


def test_invalid_data():
    service, repository, _ = make_service()
    with pytest.raises(ValueError):
        Order("1", "a@example.com", 0)
    with pytest.raises(TypeError):
        service.place("замовлення")
    with pytest.raises(TypeError):
        OrderService(object(), FakeNotifier())
    assert repository.orders == {}
