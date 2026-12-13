"""Збереження звіту."""

from abc import ABC, abstractmethod
from pathlib import Path

from project.validation import require_text


class Saver(ABC):
    """Зберігає готовий текст."""

    @abstractmethod
    def save(self, name: str, content: str) -> None:
        """Зберігає вміст під назвою name."""


class FileSaver(Saver):
    """Зберігає у файл UTF-8."""

    def save(self, name: str, content: str) -> None:
        """Записує файл."""
        Path(require_text(name, "name")).write_text(content, encoding="utf-8")


class MemorySaver(Saver):
    """Фейк: зберігає в словнику."""

    def __init__(self) -> None:
        """Створює порожнє сховище."""
        self.saved: dict[str, str] = {}

    def save(self, name: str, content: str) -> None:
        """Запам'ятовує вміст."""
        self.saved[require_text(name, "name")] = content
