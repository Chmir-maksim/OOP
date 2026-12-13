"""Тести задачі 9.9."""

import pytest

from project.task_9_9.errors import (
    DivisionByZeroError,
    ParseIntError,
    ResultError,
    UnwrapError,
)
from project.task_9_9.operations import parse_int, safe_div
from project.task_9_9.result import Result


def test_ok() -> None:
    """Успішний результат: map, unwrap, unwrap_or."""
    result = Result.ok(2).map(lambda x: x * 10)
    assert result.is_ok()
    assert result.unwrap() == 20
    assert result.unwrap_or(0) == 20


def test_err_skips_map() -> None:
    """Для err функція map не викликається."""
    calls: list[object] = []
    result = Result.err("погано").map(calls.append)
    assert not result.is_ok()
    assert calls == []
    assert result.unwrap_or(7) == 7
    with pytest.raises(UnwrapError) as info:
        result.unwrap()
    assert info.value.error == "погано"


def test_safe_div() -> None:
    """Ділення, зокрема нуля."""
    assert safe_div(10, 4).unwrap() == 2.5
    assert safe_div(0, 5).unwrap() == 0


def test_div_by_zero_chain() -> None:
    """unwrap зберігає причину помилки в ланцюжку."""
    with pytest.raises(ResultError) as info:
        safe_div(1, 0).unwrap()
    cause = info.value.__cause__
    assert isinstance(cause, DivisionByZeroError)
    assert (cause.dividend, cause.divisor) == (1, 0)


@pytest.mark.parametrize("text, number", [("42", 42), (" -7 ", -7), ("0", 0)])
def test_parse_int(text: str, number: int) -> None:
    """Коректні рядки."""
    assert parse_int(text).unwrap() == number


@pytest.mark.parametrize("value", ["", "abc", "1.5", None, 3.5])
def test_parse_int_invalid(value: object) -> None:
    """Некоректні дані дають err із вихідним значенням."""
    result = parse_int(value)  # type: ignore[arg-type]
    assert not result.is_ok()
    with pytest.raises(UnwrapError) as info:
        result.unwrap()
    assert isinstance(info.value.error, ParseIntError)
    assert info.value.error.value == value
