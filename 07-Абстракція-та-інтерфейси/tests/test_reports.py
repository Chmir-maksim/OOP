"""Тести задачі 7.2."""

import pytest

from project.task_7_2.inventory_report import InventoryReport
from project.task_7_2.report import Report
from project.task_7_2.sales_report import SalesReport


def test_sales_report_total() -> None:
    """Шапка, рядки та підсумок у підвалі."""
    text = SalesReport({"Чай": 10, "Кава": 20.5}).build()
    assert text == "=== Продажі ===\nЧай: 10.00\nКава: 20.50\nРазом: 30.50"


def test_inventory_default_footer() -> None:
    """InventoryReport успадковує підвал за замовчуванням."""
    text = InventoryReport({"Чай": 3}).build()
    assert text == "=== Склад ===\nЧай: 3 шт.\n--- Кінець звіту ---"


def test_empty_and_independent() -> None:
    """Порожній звіт працює, а зміна вхідного словника не впливає."""
    data: dict[str, float] = {}
    report = SalesReport(data)
    data["Чай"] = 5
    assert report.build() == "=== Продажі ===\nРазом: 0.00"


def test_invalid_data_and_abstract() -> None:
    """Некоректні дані та пряме створення Report."""
    with pytest.raises(ValueError):
        SalesReport({"Чай": -1})
    with pytest.raises(TypeError):
        InventoryReport({"Чай": 1.5})
    with pytest.raises(ValueError):
        InventoryReport({}, title=" ")
    with pytest.raises(TypeError):
        Report("Звіт")
