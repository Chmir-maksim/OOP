"""Читач."""

from project.validation import require_text


class Member:
    """Читач бібліотеки. Два читачі з однаковим іменем — різні особи."""

    def __init__(self, name: str) -> None:
        """Створює читача."""
        self.name = require_text(name, "name")
