"""Базовий документ."""

from abc import ABC, abstractmethod
from collections.abc import Iterable, Sequence

from project.task_6_9.elements import Element


class Document(ABC):
    """Спільний інтерфейс форматів документа."""

    separator: str = "\n\n"

    def render(self, elements: Iterable[Element]) -> str:
        """Вивести елементи по порядку; порожній набір дає порожній рядок."""
        items = list(elements)
        if not all(isinstance(item, Element) for item in items):
            raise TypeError("Усі елементи мають бути Element")
        return self.separator.join(item.render_with(self) for item in items)

    @abstractmethod
    def heading(self, text: str, level: int) -> str:
        """Оформити заголовок."""

    @abstractmethod
    def paragraph(self, text: str) -> str:
        """Оформити абзац."""

    @abstractmethod
    def bullet_list(self, items: Sequence[str]) -> str:
        """Оформити список."""
