"""Тести задачі 11.3: порядок викликів відповідає діаграмі."""

import pytest

from project.task_11_3.notifier import Notifier
from project.task_11_3.order import Order
from project.task_11_3.order_service import OrderService
from project.task_11_3.payment_gateway import PaymentGateway
from project.task_11_3.repository import Repository


class Spy(Repository, Notifier):
    """Записує виклики у спільний журнал."""

    def __init__(self, log: list[str]) -> None:
        self.log = log

    def save(self, order):
        self.log.append("save")

    def cancel(self, order):
        self.log.append("cancel")

    def send(self, recipient, message):
        self.log.append("send")


class FakeGateway(PaymentGateway):
    """Повертає заданий результат."""

    def __init__(self, log: list[str], success: bool) -> None:
        self.log, self.success = log, success

    def charge(self, amount):
        self.log.append("charge")
        return self.success


@pytest.mark.parametrize(
    "success, expected",
    [(True, ["save", "charge", "send"]), (False, ["save", "charge", "cancel"])],
)
def test_sequence(success, expected):
    log: list[str] = []
    service = OrderService(Spy(log), FakeGateway(log, success), Spy(log))
    assert service.place(Order("1", "a@example.com", 0.01)) is success
    assert log == expected


def test_invalid_order():
    with pytest.raises(ValueError):
        Order("1", "a@example.com", 0)
    log: list[str] = []
    with pytest.raises(TypeError):
        OrderService(Spy(log), FakeGateway(log, True), Spy(log)).place(None)
    assert log == []
