"""Вибір найвигіднішого методу оплати."""

from collections.abc import Iterable

from project.task_6_4.payment_method import PaymentMethod


def cheapest(methods: Iterable[PaymentMethod], amount: float) -> PaymentMethod:
    """Повернути метод з найменшою комісією (за рівності — перший)."""
    items = list(methods)
    if not items:
        raise ValueError("Список методів порожній")
    if not all(isinstance(item, PaymentMethod) for item in items):
        raise TypeError("Усі елементи мають бути платіжними методами")
    return min(items, key=lambda method: method.pay(amount)[1])
