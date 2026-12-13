"""Хор: duck typing."""

from collections.abc import Iterable


def chorus(objs: Iterable[object]) -> list[str]:
    """Зібрати цитати об'єктів; об'єкти без методу quote пропускаються."""
    result: list[str] = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if not callable(quote):
            continue
        phrase = quote()
        if not isinstance(phrase, str):
            raise TypeError("quote() має повертати рядок")
        result.append(phrase)
    return result
