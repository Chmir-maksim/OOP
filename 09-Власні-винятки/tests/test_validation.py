"""Тести задачі 9.2."""

from typing import Any

import pytest

from project.task_9_2.errors import ValidationError
from project.task_9_2.validation import collect_errors, validate_user

VALID: dict[str, Any] = {"name": "Ірина", "age": 20, "email": "i@example.com"}


def test_valid_user() -> None:
    """Коректні дані не дають помилок."""
    validate_user(VALID)
    assert collect_errors(VALID) == []


@pytest.mark.parametrize("age", [0, 150])
def test_age_bounds(age: int) -> None:
    """Межі віку входять у діапазон."""
    validate_user({**VALID, "age": age})


@pytest.mark.parametrize(
    "field, value",
    [
        ("name", "   "),
        ("name", None),
        ("age", -1),
        ("age", 151),
        ("age", "20"),
        ("age", True),
        ("email", "mail.example.com"),
    ],
)
def test_invalid_field(field: str, value: object) -> None:
    """Виняток називає проблемне поле."""
    with pytest.raises(ValidationError) as info:
        validate_user({**VALID, field: value})
    assert info.value.field == field
    assert info.value.message


def test_first_error_only() -> None:
    """validate_user зупиняється на першому полі."""
    with pytest.raises(ValidationError) as info:
        validate_user({})
    assert info.value.field == "name"


def test_collect_all_errors() -> None:
    """collect_errors повертає всі помилки по порядку."""
    errors = collect_errors({})
    assert [error.field for error in errors] == ["name", "age", "email"]
