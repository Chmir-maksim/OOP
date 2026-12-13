"""Оркестрація експорту."""

from project.task_11_4.formatters import Formatter
from project.task_11_4.report_data import ReportData
from project.task_11_4.savers import Saver
from project.validation import require_instance


def export(data: ReportData, formatter: Formatter, saver: Saver, name: str) -> str:
    """Форматує статистику, зберігає та повертає текст."""
    require_instance(data, ReportData, "data")
    require_instance(formatter, Formatter, "formatter")
    require_instance(saver, Saver, "saver")
    content = formatter.format(data)
    saver.save(name, content)
    return content
