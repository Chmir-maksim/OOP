"""Конвеєр форматувальників."""

from collections.abc import Iterable

from project.task_6_5.text_formatter import TextFormatter


class Pipeline(TextFormatter):
    """Послідовно застосовує форматувальники; сам є форматувальником."""

    def __init__(self, formatters: Iterable[TextFormatter]) -> None:
        """Зберегти копію списку форматувальників."""
        items = tuple(formatters)
        if not all(isinstance(item, TextFormatter) for item in items):
            raise TypeError("Усі елементи мають бути форматувальниками")
        self.formatters: tuple[TextFormatter, ...] = items

    def _apply(self, s: str) -> str:
        """Застосувати форматувальники по черзі."""
        for formatter in self.formatters:
            s = formatter.format(s)
        return s
