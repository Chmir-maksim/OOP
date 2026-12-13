"""Тести задачі 9.4."""

from collections.abc import Callable

import pytest

from project.task_9_4.errors import RetryError
from project.task_9_4.retry import retry


def make_unstable(failures: int, calls: list[int]) -> Callable[[], str]:
    """Функція, що падає failures разів, а потім працює."""

    def unstable() -> str:
        """Один виклик нестабільної функції."""
        calls.append(len(calls) + 1)
        if len(calls) <= failures:
            raise ConnectionError(f"спроба {len(calls)}")
        return "готово"

    return unstable


def test_success_after_failures() -> None:
    """Успіх на третій спробі, далі викликів немає."""
    calls: list[int] = []
    assert retry(make_unstable(2, calls), 5, (ConnectionError,)) == "готово"
    assert len(calls) == 3


def test_all_attempts_fail() -> None:
    """RetryError містить усі помилки та ланцюжок до останньої."""
    calls: list[int] = []
    with pytest.raises(RetryError) as info:
        retry(make_unstable(10, calls), 3, (ConnectionError,))
    errors = info.value.errors
    assert [str(error) for error in errors] == ["спроба 1", "спроба 2", "спроба 3"]
    assert info.value.__cause__ is errors[-1]


def test_single_attempt() -> None:
    """Граничний випадок: лише одна спроба."""
    calls: list[int] = []
    with pytest.raises(RetryError) as info:
        retry(make_unstable(1, calls), 1, (ConnectionError,))
    assert len(info.value.errors) == 1


def test_unexpected_exception_not_retried() -> None:
    """Виняток іншого типу летить одразу."""
    calls: list[int] = []
    with pytest.raises(ConnectionError):
        retry(make_unstable(1, calls), 3, (ValueError,))
    assert len(calls) == 1


@pytest.mark.parametrize("attempts", [0, -1])
def test_invalid_attempts(attempts: int) -> None:
    """Кількість спроб має бути додатною."""
    with pytest.raises(ValueError):
        retry(lambda: None, attempts)
