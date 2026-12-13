"""Багатофункціональний пристрій."""

from project.task_11_7.interfaces import FaxSender, Printer, Scanner
from project.validation import require_text


class MultiFunction(Printer, Scanner, FaxSender):
    """Друк, сканування та факс."""

    def print(self, document: str) -> str:
        """Друкує документ."""
        return f"Друк: {require_text(document, 'document')}"

    def scan(self, document: str) -> str:
        """Сканує документ."""
        return f"Скан: {require_text(document, 'document')}"

    def fax(self, document: str, number: str) -> str:
        """Надсилає факс."""
        document = require_text(document, "document")
        return f"Факс на {require_text(number, 'number')}: {document}"
