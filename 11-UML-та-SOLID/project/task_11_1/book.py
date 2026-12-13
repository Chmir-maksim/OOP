"""Книга."""

from project.validation import require_text


class Book:
    """Книга з назвою, автором і приватною ознакою доступності."""

    def __init__(self, title: str, author: str) -> None:
        """Створює доступну книгу."""
        self.title = require_text(title, "title")
        self.author = require_text(author, "author")
        self._available = True

    @property
    def available(self) -> bool:
        """Чи можна видати книгу."""
        return self._available

    def mark_lent(self) -> None:
        """Позначає книгу виданою."""
        if not self._available:
            raise ValueError("Книгу вже видано")
        self._available = False

    def mark_returned(self) -> None:
        """Позначає книгу поверненою."""
        if self._available:
            raise ValueError("Книга не була видана")
        self._available = True
