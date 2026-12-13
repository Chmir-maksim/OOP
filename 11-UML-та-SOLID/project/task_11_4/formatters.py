"""Форматування звіту."""

from abc import ABC, abstractmethod

from project.task_11_4.report_data import ReportData


class Formatter(ABC):
    """Перетворює статистику на текст."""

    @abstractmethod
    def format(self, data: ReportData) -> str:
        """Повертає текст звіту."""


class TextFormatter(Formatter):
    """Звичайний текст."""

    def format(self, data: ReportData) -> str:
        """Рядки «sum» та «avg»."""
        return f"sum: {data.total:.2f}\navg: {data.average:.2f}"


class CsvFormatter(Formatter):
    """Формат CSV."""

    def format(self, data: ReportData) -> str:
        """Заголовок і один рядок значень."""
        return f"sum,avg\n{data.total:.2f},{data.average:.2f}"
