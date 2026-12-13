"""Тести задачі 10.9."""

import pytest

from project.task_10_9.employee import Employee
from project.task_10_9.employee_utils import (
    dept_totals,
    group_by,
    sort_employees,
    top_n,
)

ANNA = Employee("Анна", "IT", 3000)
BORYS = Employee("Борис", "HR", 2000)
VIRA = Employee("Віра", "IT", 4000)
STAFF = [ANNA, BORYS, VIRA]


def test_sort_and_group() -> None:
    """Відділ за зростанням, зарплата за спаданням."""
    assert sort_employees(STAFF) == [BORYS, VIRA, ANNA]
    assert group_by(STAFF, lambda e: e.dept) == {"IT": [ANNA, VIRA], "HR": [BORYS]}


def test_top_and_totals() -> None:
    """Найбільші зарплати та суми по відділах."""
    assert top_n(STAFF, 2) == [VIRA, ANNA]
    assert dept_totals(STAFF) == {"IT": 7000, "HR": 2000}


def test_edge_cases() -> None:
    """Порожні дані, n=0 та n більше за кількість."""
    assert sort_employees([]) == []
    assert group_by([], str) == {}
    assert dept_totals([]) == {}
    assert top_n(STAFF, 0) == []
    assert len(top_n(STAFF, 10)) == 3


def test_invalid_data() -> None:
    """Некоректні аргументи."""
    with pytest.raises(ValueError):
        Employee("A", "IT", -1)
    with pytest.raises(TypeError):
        Employee("A", "IT", "1000")
    with pytest.raises(ValueError):
        Employee("", "IT", 1)
    with pytest.raises(ValueError):
        top_n(STAFF, -1)
    with pytest.raises(TypeError):
        group_by(STAFF, "dept")
