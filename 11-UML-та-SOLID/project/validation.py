"""Спільні перевірки вхідних даних для всіх задач."""

import math


def require_text(value: object, name: str) -> str:
    """Повертає рядок без зайвих пробілів або кидає помилку."""
    if not isinstance(value, str):
        raise TypeError(f"{name}: очікується рядок")
    if not value.strip():
        raise ValueError(f"{name}: рядок не може бути порожнім")
    return value.strip()


def require_number(value: object, name: str, minimum: float | None = None) -> float:
    """Повертає скінченне число, не менше за minimum (bool не приймається)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name}: очікується число")
    if not math.isfinite(value):
        raise ValueError(f"{name}: число має бути скінченним")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name}: значення не може бути меншим за {minimum}")
    return value


def require_instance[T](value: object, expected: type[T], name: str) -> T:
    """Перевіряє тип об'єкта та повертає його."""
    if not isinstance(value, expected):
        raise TypeError(f"{name}: очікується {expected.__name__}")
    return value
