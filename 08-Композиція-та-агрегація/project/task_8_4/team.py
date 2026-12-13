"""Команда."""

from project.task_8_4.employee import Employee


class Team:
    """Команда (зв'язок з Employee: агрегація «багато до багатьох»).

    Працівники створюються зовні; команда підтримує обидва боки зв'язку.
    """

    def __init__(self, name: str) -> None:
        """Створити порожню команду."""
        if not isinstance(name, str):
            raise TypeError("Назва має бути рядком")
        if not name.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = name
        self._members: list[Employee] = []

    @property
    def name(self) -> str:
        """Назва команди."""
        return self._name

    def members(self) -> tuple[Employee, ...]:
        """Учасники (лише для читання)."""
        return tuple(self._members)

    def add_member(self, employee: Employee) -> None:
        """Додати працівника; ValueError, якщо він уже в команді."""
        if not isinstance(employee, Employee):
            raise TypeError("Очікується Employee")
        if employee in self._members:
            raise ValueError("Працівник уже в команді")
        self._members.append(employee)
        employee._join(self)

    def remove_member(self, employee: Employee) -> None:
        """Прибрати працівника; ValueError, якщо його немає в команді."""
        if not isinstance(employee, Employee):
            raise TypeError("Очікується Employee")
        if employee not in self._members:
            raise ValueError("Працівника немає в команді")
        self._members.remove(employee)
        employee._leave(self)

    def total_salary(self) -> float:
        """Сума зарплат учасників."""
        return sum(member.salary for member in self._members)
