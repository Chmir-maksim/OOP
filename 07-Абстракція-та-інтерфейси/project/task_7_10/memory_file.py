"""Файл у пам'яті з читанням і записом."""

from project.task_7_10.readable import Readable
from project.task_7_10.writable import Writable


class MemoryFile(Readable, Writable):
    """Реалізує обидва інтерфейси; write() дописує в кінець."""

    def __init__(self, content: str = "") -> None:
        """Створити файл із початковим вмістом."""
        if not isinstance(content, str):
            raise TypeError("Вміст має бути рядком")
        self._content = content

    def read(self) -> str:
        """Повернути вміст файлу."""
        return self._content

    def write(self, text: str) -> None:
        """Дописати текст."""
        if not isinstance(text, str):
            raise TypeError("Текст має бути рядком")
        self._content += text
