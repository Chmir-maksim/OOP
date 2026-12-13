"""Старий принтер."""

from project.task_11_7.interfaces import Printer
from project.validation import require_text


class OldPrinter(Printer):
    """Лише друк, без методів-заглушок."""

    def print(self, document: str) -> str:
        """Друкує документ."""
        return f"Друк: {require_text(document, 'document')}"
