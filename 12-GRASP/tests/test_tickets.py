"""Тести задачі 12.6."""

import pytest

from project.task_12_6.adult import Adult
from project.task_12_6.child import Child
from project.task_12_6.group import Group
from project.task_12_6.senior import Senior
from project.task_12_6.ticket import Ticket
from project.task_12_6.total import total


def test_each_type() -> None:
    """Ціна кожного типу."""
    assert total([Adult()], 100) == 100
    assert total([Child()], 100) == 50
    assert total([Senior()], 100) == 70
    assert total([Group(10)], 100) == 900


def test_mixed_and_bounds() -> None:
    """Змішаний набір, порожній список, нульова ціна."""
    assert total([Adult(), Child(), Senior(), Group(1)], 100) == 310
    assert total([], 100) == 0
    assert total([Adult(), Group(3)], 0) == 0


def test_invalid_data() -> None:
    """Некоректні дані та абстрактний клас."""
    with pytest.raises(ValueError):
        Group(0)
    with pytest.raises(ValueError):
        total([Adult()], -1)
    with pytest.raises(TypeError):
        Ticket()  # type: ignore[abstract]
