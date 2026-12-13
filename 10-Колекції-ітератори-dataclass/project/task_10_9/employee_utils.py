"""Сортування, групування та підсумки по працівниках."""

import heapq
from collections.abc import Callable, Hashable, Iterable
from typing import TypeVar

from project.task_10_9.employee import Employee

T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


def sort_employees(items: Iterable[Employee]) -> list[Employee]:
    """Новий список: за відділом, а всередині - за спаданням зарплати."""
    return sorted(items, key=lambda employee: (employee.dept, -employee.salary))


def group_by(items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Згрупувати елементи за значенням key, зберігаючи порядок."""
    if not callable(key):
        raise TypeError("key має бути функцією")
    groups: dict[K, list[T]] = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups


def top_n(items: Iterable[Employee], n: int) -> list[Employee]:
    """n працівників із найбільшою зарплатою."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n має бути цілим числом")
    if n < 0:
        raise ValueError("n не може бути від'ємним")
    return heapq.nlargest(n, items, key=lambda employee: employee.salary)


def dept_totals(items: Iterable[Employee]) -> dict[str, float]:
    """Сума зарплат у кожному відділі."""
    totals: dict[str, float] = {}
    for employee in items:
        totals[employee.dept] = totals.get(employee.dept, 0) + employee.salary
    return totals
