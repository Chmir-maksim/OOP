"""Працівник."""

from __future__ import annotations

from math import isfinite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from project.task_8_4.team import Team


class Employee:
    """Працівник (зв'язок з Team: агрегація «багато до багатьох»)."""

    def __init__(self, name: str, salary: float) -> None:
        """Створити працівника без команд."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("Зарплата має бути числом")
        if not isfinite(salary) or salary < 0:
            raise ValueError("Зарплата має бути невід'ємною")
        self._name = name
        self._salary = salary
        self._teams: list[Team] = []

    @property
    def name(self) -> str:
        """Ім'я."""
        return self._name

    @property
    def salary(self) -> float:
        """Зарплата."""
        return self._salary

    def teams(self) -> tuple[Team, ...]:
        """Команди працівника (лише для читання)."""
        return tuple(self._teams)

    def _join(self, team: Team) -> None:
        """Зворотний бік зв'язку: викликається лише з Team."""
        self._teams.append(team)

    def _leave(self, team: Team) -> None:
        """Зворотний бік зв'язку: викликається лише з Team."""
        self._teams.remove(team)
