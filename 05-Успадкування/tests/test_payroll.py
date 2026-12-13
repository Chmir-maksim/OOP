"""Тести задачі 5.3."""

import pytest

from project.task_5_3.developer import Developer
from project.task_5_3.employee import Employee
from project.task_5_3.manager import Manager
from project.task_5_3.payroll import total_payroll


def test_total_payroll() -> None:
    """Сума враховує бонус і надбавку."""
    staff = [Employee("A", 100), Manager("B", 200, 50), Developer("C", 300, "middle")]
    assert total_payroll(staff) == 100 + 250 + 5300
    assert all(isinstance(person, Employee) for person in staff)


def test_boundaries() -> None:
    """Порожній список і нульові значення дають нуль."""
    assert total_payroll([]) == 0
    assert Manager("B", 0).pay() == 0
    assert Developer("C", 0, "junior").pay() == 0


def test_invalid_data() -> None:
    """Некоректні дані відхиляються."""
    with pytest.raises(ValueError):
        Employee("A", -1)
    with pytest.raises(ValueError):
        Developer("C", 100, "guru")
    with pytest.raises(TypeError):
        Manager("B", 100, None)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        total_payroll(["не працівник"])  # type: ignore[list-item]
