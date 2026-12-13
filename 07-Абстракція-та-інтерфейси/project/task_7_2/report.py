"""Абстрактний звіт (шаблонний метод)."""

from abc import ABC, abstractmethod


class Report(ABC):
    """Звіт із незмінною структурою: шапка, рядки, підвал."""

    def __init__(self, title: str) -> None:
        """Створити звіт із непорожньою назвою."""
        if not isinstance(title, str):
            raise TypeError("Назва має бути рядком")
        if not title.strip():
            raise ValueError("Назва не може бути порожньою")
        self._title = title

    def build(self) -> str:
        """Шаблонний метод: зібрати повний текст звіту."""
        return "\n".join([self._header(), *self._rows(), self._footer()])

    def _header(self) -> str:
        """Повернути шапку звіту."""
        return f"=== {self._title} ==="

    @abstractmethod
    def _rows(self) -> list[str]:
        """Повернути рядки звіту."""

    def _footer(self) -> str:
        """Повернути підвал за замовчуванням."""
        return "--- Кінець звіту ---"
