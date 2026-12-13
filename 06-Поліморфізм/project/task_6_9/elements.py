"""Елементи документа.

Кожен елемент сам викликає потрібний метод документа, тому документу
не треба перевіряти тип елемента.
"""

from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from project.task_6_9.document import Document


def check_text(value: str) -> str:
    """Перевірити, що значення є непорожнім рядком."""
    if not isinstance(value, str):
        raise TypeError("Текст має бути рядком")
    if not value.strip():
        raise ValueError("Текст не може бути порожнім")
    return value.strip()


class Element(ABC):
    """Спільний інтерфейс елементів."""

    @abstractmethod
    def render_with(self, document: "Document") -> str:
        """Вивести себе у форматі документа."""


class Heading(Element):
    """Заголовок рівня 1-6."""

    def __init__(self, text: str, level: int = 1) -> None:
        """Зберегти текст і рівень."""
        if isinstance(level, bool) or not isinstance(level, int):
            raise TypeError("Рівень має бути цілим числом")
        if not 1 <= level <= 6:
            raise ValueError("Рівень має бути від 1 до 6")
        self.text: str = check_text(text)
        self.level: int = level

    def render_with(self, document: "Document") -> str:
        """Вивести як заголовок."""
        return document.heading(self.text, self.level)


class Paragraph(Element):
    """Абзац."""

    def __init__(self, text: str) -> None:
        """Зберегти текст."""
        self.text: str = check_text(text)

    def render_with(self, document: "Document") -> str:
        """Вивести як абзац."""
        return document.paragraph(self.text)


class BulletList(Element):
    """Маркований список."""

    def __init__(self, items: Iterable[str]) -> None:
        """Зберегти копію пунктів."""
        if isinstance(items, str):
            raise TypeError("Потрібен набір пунктів, а не один рядок")
        values = tuple(check_text(item) for item in items)
        if not values:
            raise ValueError("Список не може бути порожнім")
        self.items: tuple[str, ...] = values

    def render_with(self, document: "Document") -> str:
        """Вивести як список."""
        return document.bullet_list(self.items)
