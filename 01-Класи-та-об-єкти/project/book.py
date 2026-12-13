"""Задача 1.4: книга."""


def _check_int(value: int, name: str) -> int:
    """Перевіряє, що значення — ціле число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} має бути цілим числом")
    return value


class Book:
    """Книга: назва, автор, кількість сторінок і поточна сторінка."""

    def __init__(self, title: str, author: str, pages: int, current_page: int = 0) -> None:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title не може бути порожнім")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("author не може бути порожнім")
        if _check_int(pages, "pages") <= 0:
            raise ValueError("pages має бути додатним")
        if not 0 <= _check_int(current_page, "current_page") <= pages:
            raise ValueError("current_page має бути в межах 0..pages")
        self.title: str = title
        self.author: str = author
        self.pages: int = pages
        self.current_page: int = current_page

    def read(self, n: int) -> int:
        """Читає n сторінок (не далі останньої). Повертає скільки прочитано фактично."""
        if _check_int(n, "n") < 0:
            raise ValueError("n не може бути від'ємним")
        read = min(n, self.pages - self.current_page)
        self.current_page += read
        return read

    def progress(self) -> float:
        """Відсоток прочитаного (0..100)."""
        return self.current_page / self.pages * 100

    def is_finished(self) -> bool:
        """Чи прочитана вся книга."""
        return self.current_page == self.pages

    def __repr__(self) -> str:
        return f"Book({self.title!r}, {self.author!r}, {self.pages})"
