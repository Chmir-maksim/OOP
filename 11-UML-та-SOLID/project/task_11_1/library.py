"""Бібліотека."""

from project.task_11_1.book import Book
from project.task_11_1.library_error import LibraryError
from project.task_11_1.loan import Loan
from project.task_11_1.member import Member
from project.validation import require_instance, require_text


class Library:
    """Агрегує книги та читачів і володіє (композиція) журналом позик."""

    def __init__(self) -> None:
        """Створює порожню бібліотеку."""
        self._books: list[Book] = []
        self._members: list[Member] = []
        self._loans: list[Loan] = []
        self._active: set[Loan] = set()

    @property
    def loans(self) -> tuple[Loan, ...]:
        """Увесь журнал позик (лише для читання)."""
        return tuple(self._loans)

    @property
    def active_loans(self) -> tuple[Loan, ...]:
        """Неповернені позики."""
        return tuple(loan for loan in self._loans if loan in self._active)

    def add_book(self, book: Book) -> None:
        """Додає книгу до фонду."""
        require_instance(book, Book, "book")
        if book in self._books:
            raise LibraryError("Цю книгу вже додано")
        self._books.append(book)

    def register(self, member: Member) -> None:
        """Реєструє читача."""
        require_instance(member, Member, "member")
        if member in self._members:
            raise LibraryError("Читача вже зареєстровано")
        self._members.append(member)

    def lend(self, member: Member, title: str) -> Loan:
        """Видає перший доступний примірник книги з назвою title."""
        require_instance(member, Member, "member")
        title = require_text(title, "title")
        if member not in self._members:
            raise LibraryError("Читача не зареєстровано")
        copies = [book for book in self._books if book.title == title]
        if not copies:
            raise LibraryError(f"Книги «{title}» немає")
        book = next((copy for copy in copies if copy.available), None)
        if book is None:
            raise LibraryError(f"Книгу «{title}» вже видано")
        book.mark_lent()
        loan = Loan(member, book)
        self._loans.append(loan)
        self._active.add(loan)
        return loan

    def return_book(self, loan: Loan) -> None:
        """Приймає книгу за позикою з власного журналу."""
        require_instance(loan, Loan, "loan")
        if loan not in self._active:
            raise LibraryError("Такої активної позики немає")
        loan.book.mark_returned()
        self._active.remove(loan)
