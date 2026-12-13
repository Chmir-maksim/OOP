"""Працівник."""

from dataclasses import dataclass

from project.validation import require_number, require_text


@dataclass(frozen=True)
class Employee:
    """Лише дані працівника."""

    name: str
    position: str
    base_salary: float

    def __post_init__(self) -> None:
        """Перевіряє поля."""
        require_text(self.name, "name")
        require_text(self.position, "position")
        require_number(self.base_salary, "base_salary", 0)
