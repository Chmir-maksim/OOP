"""Перевірка даних користувача."""

from collections.abc import Callable, Mapping
from typing import Any

from project.task_9_2.errors import ValidationError


def _check_name(data: Mapping[str, Any]) -> None:
    """Ім'я має бути непорожнім рядком."""
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("name", "ім'я не може бути порожнім")


def _check_age(data: Mapping[str, Any]) -> None:
    """Вік має бути цілим числом від 0 до 150."""
    age = data.get("age")
    # bool є підкласом int, тому відсікаємо його окремо.
    if not isinstance(age, int) or isinstance(age, bool) or not 0 <= age <= 150:
        raise ValidationError("age", "вік має бути цілим числом 0..150")


def _check_email(data: Mapping[str, Any]) -> None:
    """Email має бути рядком із символом '@'."""
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        raise ValidationError("email", "email має містити '@'")


_CHECKS: tuple[Callable[[Mapping[str, Any]], None], ...] = (
    _check_name,
    _check_age,
    _check_email,
)


def validate_user(data: Mapping[str, Any]) -> None:
    """Перевірити дані та кинути помилку на першому проблемному полі."""
    for check in _CHECKS:
        check(data)


def collect_errors(data: Mapping[str, Any]) -> list[ValidationError]:
    """Повернути список усіх помилок (порожній, якщо дані коректні)."""
    errors: list[ValidationError] = []
    for check in _CHECKS:
        try:
            check(data)
        except ValidationError as error:
            errors.append(error)
    return errors
