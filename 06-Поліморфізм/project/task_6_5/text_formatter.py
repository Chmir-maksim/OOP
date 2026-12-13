"""Базовий форматувальник тексту."""

from abc import ABC, abstractmethod


class TextFormatter(ABC):
    """Спільний інтерфейс форматувальників."""

    def format(self, s: str) -> str:
        """Перевірити вхідні дані та відформатувати рядок."""
        if not isinstance(s, str):
            raise TypeError("Очікується рядок")
        return self._apply(s)

    @abstractmethod
    def _apply(self, s: str) -> str:
        """Перетворити перевірений рядок."""
