"""Тести задачі 11.4."""

import pytest

from project.task_11_4.export import export
from project.task_11_4.formatters import CsvFormatter, TextFormatter
from project.task_11_4.report_data import ReportData
from project.task_11_4.savers import FileSaver, MemorySaver


def legacy_report(values: list[float]) -> str:
    """Початковий варіант «усе в одному» (відтворений за описом)."""
    total = sum(values)
    avg = total / len(values) if values else 0
    return f"sum: {total:.2f}\navg: {avg:.2f}"


@pytest.mark.parametrize("values", [[1, 2, 3], [], [0], [-5, 2.5]])
def test_behaviour_preserved(values):
    saver = MemorySaver()
    export(ReportData(values), TextFormatter(), saver, "r.txt")
    assert saver.saved["r.txt"] == legacy_report(values)


def test_csv():
    assert export(ReportData([2, 4]), CsvFormatter(), MemorySaver(), "r") == "sum,avg\n6.00,3.00"


def test_file_saver(tmp_path):
    FileSaver().save(str(tmp_path / "r.txt"), "звіт")
    assert (tmp_path / "r.txt").read_text(encoding="utf-8") == "звіт"


@pytest.mark.parametrize("bad", ["1", None, True, float("nan")])
def test_invalid_values(bad):
    with pytest.raises((TypeError, ValueError)):
        ReportData([bad])
