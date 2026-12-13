"""Задача 2.1: працівник."""
import math


class Employee:
    """Працівник: ім'я та зарплата. Атрибут класу `count` рахує створені об'єкти."""

    count: int = 0  # атрибут класу — спільний лічильник

    def __init__(self, name: str, salary: float = 10000) -> None:
        """Створює працівника (зарплата за замовчуванням 10000)."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name не може бути порожнім")
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("salary має бути числом")
        if not math.isfinite(salary) or salary < 0:
            raise ValueError("salary не може бути від'ємною")
        self.name: str = name
        self.salary: float = salary
        Employee.count += 1  # лічимо лише успішно створені об'єкти

    def raise_salary(self, percent: float) -> float:
        """Підвищує зарплату на percent % (>= 0) і повертає нову зарплату."""
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("percent має бути числом")
        if not math.isfinite(percent) or percent < 0:
            raise ValueError("percent не може бути від'ємним")
        self.salary *= 1 + percent / 100
        return self.salary
