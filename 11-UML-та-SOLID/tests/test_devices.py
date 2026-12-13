"""Тести задачі 11.7."""

import pytest

from project.task_11_7.interfaces import FaxSender, Printer, Scanner
from project.task_11_7.multi_function import MultiFunction
from project.task_11_7.old_printer import OldPrinter
from project.task_11_7.print_job import run_print_job


@pytest.mark.parametrize("device", [OldPrinter(), MultiFunction()])
def test_print_job(device):
    assert run_print_job(device, "звіт") == "Друк: звіт"


def test_interfaces_are_separated():
    old = OldPrinter()
    assert not isinstance(old, (Scanner, FaxSender))
    assert not hasattr(old, "scan") and not hasattr(old, "fax")


def test_multi_function():
    device = MultiFunction()
    assert device.scan("a") == "Скан: a"
    assert device.fax("a", "123") == "Факс на 123: a"


def test_fake_printer():
    class FakePrinter(Printer):
        def print(self, document):
            return document.upper()

    assert run_print_job(FakePrinter(), "a") == "A"


def test_invalid_data():
    with pytest.raises(ValueError):
        run_print_job(OldPrinter(), "")
    with pytest.raises(TypeError):
        run_print_job(object())
