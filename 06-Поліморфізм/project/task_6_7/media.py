"""Базовий медіафайл."""

from abc import ABC, abstractmethod


class Media(ABC):
    """Медіа з назвою та тривалістю в секундах."""

    def __init__(self, title: str, seconds: int) -> None:
        """Перевірити та зберегти назву й тривалість."""
        if not isinstance(title, str):
            raise TypeError("Назва має бути рядком")
        if not title.strip():
            raise ValueError("Назва не може бути порожньою")
        if isinstance(seconds, bool) or not isinstance(seconds, int):
            raise TypeError("Тривалість має бути цілим числом секунд")
        if seconds <= 0:
            raise ValueError("Тривалість має бути додатною")
        self.title: str = title.strip()
        self._seconds: int = seconds

    def duration(self) -> int:
        """Тривалість у секундах."""
        return self._seconds

    @abstractmethod
    def play(self) -> str:
        """Відтворити медіа."""
