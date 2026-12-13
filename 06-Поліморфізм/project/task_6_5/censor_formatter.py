"""Цензура слів."""

import re
from collections.abc import Iterable

from project.task_6_5.text_formatter import TextFormatter


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками (без урахування регістру)."""

    def __init__(self, words: Iterable[str]) -> None:
        """Зберегти копію списку заборонених слів."""
        if isinstance(words, str):
            raise TypeError("Потрібен набір слів, а не один рядок")
        items = list(words)
        if not all(isinstance(word, str) for word in items):
            raise TypeError("Кожне слово має бути рядком")
        if not all(word.strip() for word in items):
            raise ValueError("Слово не може бути порожнім")
        self.words: tuple[str, ...] = tuple(word.strip() for word in items)

    def _apply(self, s: str) -> str:
        """Замінити лише цілі слова, а не частини інших слів."""
        if not self.words:
            return s
        ordered = sorted(self.words, key=len, reverse=True)
        pattern = r"(?<!\w)(?:" + "|".join(map(re.escape, ordered)) + r")(?!\w)"
        return re.sub(pattern, lambda m: "*" * len(m[0]), s, flags=re.IGNORECASE)
