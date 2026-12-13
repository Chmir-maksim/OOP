"""Книга."""

from project.task_5_8.eq_mixin import EqMixin
from project.task_5_8.repr_mixin import ReprMixin


class Book(ReprMixin, EqMixin):
    """Книга з назвою, автором та роком видання."""

    def __init__(self, title: str, author: str, year: int) -> None:
        """Перевірити та зберегти дані книги."""
        super().__init__()
        for value in (title, author):
            if not isinstance(value, str):
                raise TypeError("Назва та автор мають бути рядками")
            if not value.strip():
                raise ValueError("Назва та автор не можуть бути порожніми")
        if isinstance(year, bool) or not isinstance(year, int):
            raise TypeError("Рік має бути цілим числом")
        if year < 1:
            raise ValueError("Рік має бути додатним")
        self.title: str = title.strip()
        self.author: str = author.strip()
        self.year: int = year
