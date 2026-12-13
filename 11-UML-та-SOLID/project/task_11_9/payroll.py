"""Оркестрація нарахування."""

from collections.abc import Mapping

from project.task_11_9.employee import Employee
from project.task_11_9.payslip_formatter import PayslipFormatter
from project.task_11_9.repository import EmployeeRepository
from project.task_11_9.salary_strategy import SalaryStrategy
from project.validation import require_instance


class Payroll:
    """Поєднує стратегії, сховище та форматувальник."""

    def __init__(
        self,
        strategies: Mapping[str, SalaryStrategy],
        repository: EmployeeRepository,
        formatter: PayslipFormatter,
    ) -> None:
        """Отримує залежності ззовні."""
        for strategy in strategies.values():
            require_instance(strategy, SalaryStrategy, "strategy")
        self._strategies = dict(strategies)
        self._repository = require_instance(repository, EmployeeRepository, "repository")
        self._formatter = require_instance(formatter, PayslipFormatter, "formatter")

    def process(self, employee: Employee) -> str:
        """Рахує зарплату, зберігає працівника та повертає лист."""
        require_instance(employee, Employee, "employee")
        strategy = self._strategies.get(employee.position)
        if strategy is None:
            raise ValueError(f"Невідома посада: {employee.position}")
        payslip = self._formatter.format(employee, strategy.calculate(employee))
        self._repository.save(employee)
        return payslip
