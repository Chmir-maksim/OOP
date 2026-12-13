"""Тести задачі 12.7."""

import pytest

from project.task_12_7.invoice import Invoice
from project.task_12_7.invoice_repository import InvoiceRepository


def test_save_and_find() -> None:
    """Збереження, пошук, загальна сума."""
    repo = InvoiceRepository()
    invoice = Invoice("A-1", 100)
    repo.save(invoice)
    repo.save(Invoice("A-2", 50.5))
    assert repo.find("A-1") == invoice
    assert repo.total_amount() == 150.5


def test_same_number_replaces() -> None:
    """Повторний save замінює запис."""
    repo = InvoiceRepository()
    repo.save(Invoice("A-1", 100))
    repo.save(Invoice("A-1", 30))
    assert repo.find("A-1") == Invoice("A-1", 30)
    assert repo.total_amount() == 30


def test_empty_and_invalid() -> None:
    """Порожнє сховище та некоректні рахунки."""
    repo = InvoiceRepository()
    assert repo.find("нема") is None
    assert repo.total_amount() == 0
    assert not hasattr(Invoice("A-1", 0), "save")
    with pytest.raises(ValueError):
        Invoice("", 1)
    with pytest.raises(ValueError):
        Invoice("A-1", -1)
