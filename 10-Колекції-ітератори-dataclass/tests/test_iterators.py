"""Тести задачі 10.4."""

import pytest

from project.task_10_4.countdown import Countdown
from project.task_10_4.fibonacci import Fibonacci


def test_fibonacci_exhaustible() -> None:
    """Другий обхід того самого ітератора порожній."""
    fib = Fibonacci(7)
    assert iter(fib) is fib
    assert list(fib) == [0, 1, 1, 2, 3, 5, 8]
    assert list(fib) == []
    with pytest.raises(StopIteration):
        next(fib)


def test_countdown_repeatable() -> None:
    """Кожен обхід незалежний і починається спочатку."""
    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]
    first, second = iter(countdown), iter(countdown)
    assert (next(first), next(first), next(second)) == (3, 2, 3)


def test_zero() -> None:
    """Граничний випадок: порожні послідовності."""
    assert list(Fibonacci(0)) == []
    assert list(Countdown(0)) == []


@pytest.mark.parametrize("cls", [Fibonacci, Countdown])
def test_invalid_n(cls: type) -> None:
    """Від'ємне або неціле n."""
    with pytest.raises(ValueError):
        cls(-1)
    with pytest.raises(TypeError):
        cls(2.5)
