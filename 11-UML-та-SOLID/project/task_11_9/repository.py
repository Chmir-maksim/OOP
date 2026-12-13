"""Сховище працівників."""

from abc import ABC, abstractmethod

from project.task_11_9.employee import Employee


class EmployeeRepository(ABC):
    """Абстракція сховища."""

    @abstractmethod
    def save(self, employee: Employee) -> None:
        """Зберігає працівника."""


class InMemoryEmployeeRepository(EmployeeRepository):
    """Сховище в пам'яті (замість БД)."""

    def __init__(self) -> None:
        """Створює порожнє сховище."""
        self.employees: dict[str, Employee] = {}

    def save(self, employee: Employee) -> None:
        """Зберігає за іменем."""
        self.employees[employee.name] = employee
