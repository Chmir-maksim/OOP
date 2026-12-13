"""Тести задачі 9.8."""

from collections.abc import Callable

import pytest

from project.task_9_8.errors import InvariantError
from project.task_9_8.interval import Interval


def test_operations() -> None:
    """Звичайні операції."""
    interval = Interval(1, 5)
    interval.shift(2)
    interval.widen(1)
    interval.set_lo(0)
    assert (interval.lo, interval.hi) == (0, 8)


def test_boundary_lo_equals_hi() -> None:
    """Граничний випадок: інтервал з однієї точки."""
    interval = Interval(1, 5)
    interval.widen(-2)
    assert (interval.lo, interval.hi) == (3, 3)
    interval.set_lo(3)
    assert interval.lo == 3


@pytest.mark.parametrize(
    "action",
    [
        lambda i: i.set_lo(6),
        lambda i: i.widen(-3),
        lambda i: i.shift(float("nan")),
        lambda i: i.set_lo(float("nan")),
    ],
)
def test_state_unchanged_on_error(action: Callable[[Interval], None]) -> None:
    """Невдала операція не змінює об'єкт."""
    interval = Interval(1, 5)
    with pytest.raises(InvariantError):
        action(interval)
    assert (interval.lo, interval.hi) == (1, 5)


def test_invalid_constructor() -> None:
    """Не можна створити інтервал з lo > hi."""
    with pytest.raises(InvariantError) as info:
        Interval(2, 1)
    assert (info.value.lo, info.value.hi, info.value.operation) == (2, 1, "__init__")
