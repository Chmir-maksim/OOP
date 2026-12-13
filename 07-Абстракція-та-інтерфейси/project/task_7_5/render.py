"""Малювання об'єктів, що відповідають протоколу."""

from collections.abc import Iterable

from project.task_7_5.drawable import Drawable


def render_all(items: Iterable[object]) -> list[str]:
    """Намалювати лише ті елементи, що відповідають Drawable.

    Класи (а не їх об'єкти) та об'єкти з невикликним draw пропускаються.
    """
    if not isinstance(items, Iterable):
        raise TypeError("items має бути ітерованим")
    return [
        item.draw()
        for item in items
        if not isinstance(item, type)
        and isinstance(item, Drawable)
        and callable(item.draw)
    ]
