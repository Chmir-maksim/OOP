"""Ситуативний поліморфізм через functools.singledispatch."""

from functools import singledispatch


@singledispatch
def describe(x: object) -> str:
    """Описати значення будь-якого іншого типу."""
    return f"Невідомий тип: {type(x).__name__}"


@describe.register
def _(x: int) -> str:
    """Описати ціле число (bool теж є int)."""
    return f"Ціле число: {x}"


@describe.register
def _(x: float) -> str:
    """Описати дійсне число."""
    return f"Дійсне число: {x}"


@describe.register
def _(x: str) -> str:
    """Описати рядок."""
    return f"Рядок довжиною {len(x)}: «{x}»"


@describe.register
def _(x: list) -> str:
    """Описати список."""
    return f"Список з {len(x)} елементів"


@describe.register
def _(x: dict) -> str:
    """Описати словник."""
    return f"Словник з {len(x)} ключів"
