"""Тести задачі 6.4."""

import pytest

from project.task_6_4.card import Card
from project.task_6_4.cheapest import cheapest
from project.task_6_4.crypto import Crypto
from project.task_6_4.paypal import PayPal


def test_fees() -> None:
    """Комісії трьох методів."""
    assert Card().pay(1000) == (1015.0, 15.0)
    assert PayPal().pay(1000) == (1035.0, 35.0)
    assert Crypto().pay(1000) == (1005.0, 5.0)


def test_cheapest_and_small_amount() -> None:
    """Найдешевший метод; мінімальна сума."""
    crypto = Crypto()
    assert cheapest([Card(), PayPal(), crypto], 1000) is crypto
    assert PayPal().pay(0.01) == (5.01, 5.0)


@pytest.mark.parametrize("amount", [0, -5, float("nan"), float("inf")])
def test_bad_amount(amount: float) -> None:
    """Недодатні та нескінченні суми."""
    with pytest.raises(ValueError):
        Card().pay(amount)


def test_bad_types() -> None:
    """Неправильні типи та порожній список."""
    with pytest.raises(TypeError):
        Card().pay("100")
    with pytest.raises(ValueError):
        cheapest([], 100)
    with pytest.raises(TypeError):
        cheapest([object()], 100)
