"""Стратегії розрахунку зарплати."""

from abc import ABC, abstractmethod

from project.task_11_9.employee import Employee


class SalaryStrategy(ABC):
    """Спосіб розрахунку зарплати."""

    @abstractmethod
    def calculate(self, employee: Employee) -> float:
        """Повертає зарплату."""


class DeveloperSalary(SalaryStrategy):
    """Оклад плюс 10 %."""

    def calculate(self, employee: Employee) -> float:
        """Зарплата розробника."""
        return round(employee.base_salary * 1.10, 2)


class ManagerSalary(SalaryStrategy):
    """Оклад плюс 20 %."""

    def calculate(self, employee: Employee) -> float:
        """Зарплата менеджера."""
        return round(employee.base_salary * 1.20, 2)


class InternSalary(SalaryStrategy):
    """Половина окладу."""

    def calculate(self, employee: Employee) -> float:
        """Стипендія стажера."""
        return round(employee.base_salary * 0.50, 2)
