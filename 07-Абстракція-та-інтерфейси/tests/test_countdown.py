"""Тести задачі 7.8."""

from collections.abc import Sequence

import pytest

from project.task_7_8.countdown import Countdown


def test_sequence_methods() -> None:
    """Обхід, in, index, count та reversed працюють безкоштовно."""
    countdown = Countdown(3)
    assert isinstance(countdown, Sequence)
    assert list(countdown) == [3, 2, 1, 0]
    assert 2 in countdown and 4 not in countdown
    assert countdown.index(1) == 2
    assert countdown.count(3) == 1
    assert list(reversed(countdown)) == [0, 1, 2, 3]


def test_boundaries() -> None:
    """n=0, від'ємний індекс і зріз."""
    assert list(Countdown(0)) == [0]
    assert Countdown(3)[-1] == 0
    assert Countdown(3)[1:3] == [2, 1]
    with pytest.raises(IndexError):
        Countdown(3)[4]


@pytest.mark.parametrize(
    ("value", "error"),
    [(-1, ValueError), (1.5, TypeError), (True, TypeError)],
)
def test_invalid_n(value: int, error: type) -> None:
    """Некоректний початок відліку."""
    with pytest.raises(error):
        Countdown(value)


def test_abstract_and_bad_index() -> None:
    """Sequence не створюється напряму; індекс має бути цілим."""
    with pytest.raises(TypeError):
        Sequence()
    with pytest.raises(TypeError):
        Countdown(3)["0"]
