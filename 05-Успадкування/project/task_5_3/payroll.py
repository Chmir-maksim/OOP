"""Розрахунок фонду оплати праці."""

from collections.abc import Iterable

from project.task_5_3.employee import Employee


def total_payroll(employees: Iterable[Employee]) -> float:
    """Повернути суму виплат усім працівникам (0.0 для порожнього списку)."""
    total = 0.0
    for employee in employees:
        if not isinstance(employee, Employee):
            raise TypeError("У списку мають бути лише працівники")
        total += employee.pay()
    return total
