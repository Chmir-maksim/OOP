"""Тести задачі 10.3."""

from dataclasses import dataclass

import pytest

from project.task_10_3.cart import Cart


def test_add_and_total() -> None:
    """Звичайний випадок."""
    cart = Cart()
    cart.add("Хліб", 25.5, 2)
    cart.add("Молоко", 40, 1)
    assert cart.total() == 91


def test_empty_cart_and_independent_lists() -> None:
    """Порожній кошик; кошики не діляться списком."""
    first, second = Cart(), Cart()
    first.add("Сир", 100, 1)
    assert second.total() == 0
    assert second.items == []
    assert first.items is not second.items


def test_mutable_default_forbidden() -> None:
    """items: list = [] у dataclass заборонено."""
    with pytest.raises(ValueError, match="default_factory"):

        @dataclass
        class BadCart:
            """Некоректне оголошення."""

            items: list = []


@pytest.mark.parametrize(
    "name, price, qty, error",
    [
        ("", 1, 1, ValueError),
        ("x", -1, 1, ValueError),
        ("x", 1, 0, ValueError),
        ("x", 1, 1.5, TypeError),
        ("x", "1", 1, TypeError),
    ],
)
def test_invalid_item(name, price, qty, error: type[Exception]) -> None:
    """Некоректна позиція не потрапляє в кошик."""
    cart = Cart()
    with pytest.raises(error):
        cart.add(name, price, qty)
    assert cart.items == []
