"""Розрахунковий лист."""

from abc import ABC, abstractmethod

from project.task_11_9.employee import Employee


class PayslipFormatter(ABC):
    """Абстракція форматувальника."""

    @abstractmethod
    def format(self, employee: Employee, salary: float) -> str:
        """Повертає текст листа."""


class TextPayslipFormatter(PayslipFormatter):
    """Текстовий лист."""

    def format(self, employee: Employee, salary: float) -> str:
        """Ім'я, посада, сума."""
        return f"{employee.name} ({employee.position}): {salary:.2f}"
