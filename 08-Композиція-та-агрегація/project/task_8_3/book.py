"""Книга, що існує незалежно від бібліотеки."""

from weakref import ref


class Book:
    """Книга (зв'язок з Library та Reader: агрегація).

    Книга пам'ятає власника лише слабким посиланням, тому не може бути
    у двох місцях одночасно і не утримує бібліотеку в пам'яті.
    """

    def __init__(self, title: str, author: str) -> None:
        """Створити книгу з назвою та автором."""
        for value in (title, author):
            if not isinstance(value, str):
                raise TypeError("Назва та автор мають бути рядками")
            if not value.strip():
                raise ValueError("Назва та автор не можуть бути порожніми")
        self._title = title
        self._author = author
        self._holder: ref | None = None

    @property
    def title(self) -> str:
        """Назва книги."""
        return self._title

    @property
    def author(self) -> str:
        """Автор книги."""
        return self._author

    def _claim(self, holder: object) -> None:
        """Закріпити книгу за власником (лише для Library та Reader)."""
        if self._holder is not None and self._holder() is not None:
            raise ValueError("Книга вже перебуває в бібліотеці або в читача")
        self._holder = ref(holder)

    def _release(self) -> None:
        """Звільнити книгу (лише для Library та Reader)."""
        self._holder = None
