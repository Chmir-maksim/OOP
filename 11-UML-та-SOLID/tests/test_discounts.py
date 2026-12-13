"""Тести задачі 11.5."""

import pytest

from project.task_11_5.discount import Discount
from project.task_11_5.employee_discount import EmployeeDiscount
from project.task_11_5.price import price
from project.task_11_5.regular_discount import RegularDiscount
from project.task_11_5.student_discount import StudentDiscount
from project.task_11_5.vip_discount import VipDiscount


def legacy_price(kind: str, amount: float) -> float:
    """Початковий ланцюжок if/elif (ставки обрано для прикладу)."""
    if kind == "regular":
        return amount
    elif kind == "vip":
        return round(amount * 0.8, 2)
    elif kind == "student":
        return round(amount * 0.9, 2)
    raise ValueError(kind)


@pytest.mark.parametrize(
    "kind, discount",
    [("regular", RegularDiscount()), ("vip", VipDiscount()), ("student", StudentDiscount())],
)
@pytest.mark.parametrize("amount", [0, 99.99, 1000])
def test_behaviour_preserved(kind, discount, amount):
    assert price(discount, amount) == legacy_price(kind, amount)


def test_extension_employee():
    assert price(EmployeeDiscount(), 100) == 70


def test_new_strategy_without_changes():
    class Half(Discount):
        rate = 0.5

    assert price(Half(), 10) == 5


@pytest.mark.parametrize("amount", [-1, "10", float("inf")])
def test_invalid_amount(amount):
    with pytest.raises((TypeError, ValueError)):
        price(VipDiscount(), amount)


def test_invalid_discount():
    with pytest.raises(TypeError):
        price("vip", 10)
