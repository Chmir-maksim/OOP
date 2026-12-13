"""Тести задачі 11.9."""

import pytest

from project.task_11_9.employee import Employee
from project.task_11_9.payroll import Payroll
from project.task_11_9.payslip_formatter import TextPayslipFormatter
from project.task_11_9.repository import InMemoryEmployeeRepository
from project.task_11_9.salary_strategy import (
    DeveloperSalary,
    InternSalary,
    ManagerSalary,
    SalaryStrategy,
)

STRATEGIES = {"developer": DeveloperSalary(), "manager": ManagerSalary(), "intern": InternSalary()}


def legacy_salary(position: str, base: float) -> float:
    """Початкова логіка з if (коефіцієнти обрано для прикладу)."""
    if position == "developer":
        return round(base * 1.1, 2)
    if position == "manager":
        return round(base * 1.2, 2)
    return round(base * 0.5, 2)


def make_payroll(strategies=STRATEGIES) -> tuple[Payroll, InMemoryEmployeeRepository]:
    """Payroll зі сховищем у пам'яті."""
    repository = InMemoryEmployeeRepository()
    return Payroll(strategies, repository, TextPayslipFormatter()), repository


@pytest.mark.parametrize("position", ["developer", "manager", "intern"])
@pytest.mark.parametrize("base", [0, 1000, 1234.56])
def test_behaviour_preserved(position, base):
    payroll, repository = make_payroll()
    text = payroll.process(Employee("Ігор", position, base))
    assert text == f"Ігор ({position}): {legacy_salary(position, base):.2f}"
    assert "Ігор" in repository.employees


def test_new_position_without_changes():
    class DirectorSalary(SalaryStrategy):
        def calculate(self, employee):
            return employee.base_salary * 2

    payroll, _ = make_payroll({**STRATEGIES, "director": DirectorSalary()})
    assert payroll.process(Employee("Ада", "director", 10)).endswith("20.00")


def test_unknown_position_is_not_saved():
    payroll, repository = make_payroll()
    with pytest.raises(ValueError):
        payroll.process(Employee("Ада", "pilot", 10))
    assert repository.employees == {}


def test_negative_salary():
    with pytest.raises(ValueError):
        Employee("Ада", "developer", -1)
