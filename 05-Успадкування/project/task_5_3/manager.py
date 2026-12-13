"""Менеджер."""

from project.task_5_3.employee import Employee, require_amount


class Manager(Employee):
    """Працівник з бонусом."""

    def __init__(self, name: str, rate: float, bonus: float = 0.0) -> None:
        """Викликати конструктор Employee та зберегти бонус."""
        super().__init__(name, rate)
        self.bonus: float = require_amount(bonus, "Бонус")

    def pay(self) -> float:
        """Додати бонус до базової виплати."""
        return super().pay() + self.bonus
