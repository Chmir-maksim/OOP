"""Завдання друку."""

from project.task_11_7.interfaces import Printer
from project.validation import require_instance


def run_print_job(printer: Printer, document: str = "Тестова сторінка") -> str:
    """Потребує лише вміння друкувати."""
    return require_instance(printer, Printer, "printer").print(document)
