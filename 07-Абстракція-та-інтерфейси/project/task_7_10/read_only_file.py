"""Файл лише для читання."""

from project.task_7_10.readable import Readable


class ReadOnlyFile(Readable):
    """Реалізує лише інтерфейс Readable."""

    def __init__(self, content: str) -> None:
        """Створити файл із незмінним вмістом."""
        if not isinstance(content, str):
            raise TypeError("Вміст має бути рядком")
        self._content = content

    def read(self) -> str:
        """Повернути вміст файлу."""
        return self._content
