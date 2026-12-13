"""Тести задачі 10.2."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from project.task_10_2.money import Money


def test_add_returns_new_object() -> None:
    """Додавання не змінює доданки."""
    first, second = Money(0.1), Money(0.2)
    assert first.add(second) == Money(Decimal("0.3"))
    assert first == Money(0.1)


def test_hashable() -> None:
    """Однакові значення - один елемент множини й один ключ."""
    assert len({Money(5), Money(5), Money(5, "USD")}) == 2
    assert {Money(5): "ціна"}[Money(5)] == "ціна"


def test_frozen_and_zero() -> None:
    """Нуль дозволений, а поле змінити не можна."""
    money = Money(0)
    with pytest.raises(FrozenInstanceError):
        money.amount = Decimal(1)


@pytest.mark.parametrize(
    "amount, currency, error",
    [
        (-1, "UAH", ValueError),
        (float("inf"), "UAH", ValueError),
        ("10", "UAH", TypeError),
        (10, "грн.", ValueError),
        (10, "usd", ValueError),
    ],
)
def test_invalid_data(amount, currency: str, error: type[Exception]) -> None:
    """Некоректна сума або валюта."""
    with pytest.raises(error):
        Money(amount, currency)


def test_add_errors() -> None:
    """Різні валюти та чужі типи додавати не можна."""
    with pytest.raises(ValueError):
        Money(1).add(Money(1, "USD"))
    with pytest.raises(TypeError):
        Money(1).add(1)
