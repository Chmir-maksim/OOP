"""Позика."""

from dataclasses import dataclass

from project.task_11_1.book import Book
from project.task_11_1.member import Member
from project.validation import require_instance


@dataclass(frozen=True, eq=False)
class Loan:
    """Незмінний запис про видачу книги читачеві."""

    member: Member
    book: Book

    def __post_init__(self) -> None:
        """Перевіряє типи полів."""
        require_instance(self.member, Member, "member")
        require_instance(self.book, Book, "book")
