"""Працівник."""

import math
from dataclasses import dataclass


@dataclass
class Employee:
    """Працівник: ім'я, відділ і зарплата."""

    name: str
    dept: str
    salary: float

    def __post_init__(self) -> None:
        """Перевірити дані працівника."""
        for value in (self.name, self.dept):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Ім'я та відділ мають бути непорожніми рядками")
        if isinstance(self.salary, bool) or not isinstance(self.salary, (int, float)):
            raise TypeError("Зарплата має бути числом")
        if not math.isfinite(self.salary) or self.salary < 0:
            raise ValueError("Зарплата має бути скінченною та невід'ємною")
