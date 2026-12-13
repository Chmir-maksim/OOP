"""Тести задачі 10.5."""

from collections.abc import Iterator

import pytest

from project.task_10_5.generators import chunks, primes, take, windows


def tracked(log: list[int]) -> Iterator[int]:
    """Нескінченне джерело, що записує кожен виданий елемент."""
    number = 0
    while True:
        log.append(number)
        yield number
        number += 1


def test_chunks_windows_primes() -> None:
    """Звичайні випадки."""
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(windows("abcd", 3)) == [("a", "b", "c"), ("b", "c", "d")]
    assert list(take(primes(), 8)) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_edge_cases() -> None:
    """Порожнє джерело, замале вікно, take(0)."""
    assert list(chunks([], 3)) == []
    assert list(windows([1, 2], 3)) == []
    assert list(take([1, 2], 0)) == []
    assert list(take([1, 2], 10)) == [1, 2]


@pytest.mark.parametrize(
    "function, expected_reads",
    [(chunks, 3), (windows, 3), (take, 1)],
)
def test_laziness(function, expected_reads: int) -> None:
    """До next() нічого не читається, далі - лише необхідне."""
    log: list[int] = []
    generator = function(tracked(log), 3)
    assert log == []
    next(generator)
    assert len(log) == expected_reads


def test_take_reads_nothing_extra() -> None:
    """take не забирає з джерела (n+1)-й елемент."""
    source = iter([1, 2, 3])
    assert list(take(source, 2)) == [1, 2]
    assert next(source) == 3


@pytest.mark.parametrize(
    "call, error",
    [
        (lambda: chunks([1], 0), ValueError),
        (lambda: windows([1], -1), ValueError),
        (lambda: take([1], -1), ValueError),
        (lambda: chunks([1], 1.5), TypeError),
        (lambda: take(5, 1), TypeError),
    ],
)
def test_invalid_arguments(call, error: type[Exception]) -> None:
    """Помилка виникає одразу під час виклику."""
    with pytest.raises(error):
        call()
