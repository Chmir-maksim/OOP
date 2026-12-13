"""Студент з оцінками."""

from dataclasses import dataclass, field


@dataclass
class Student:
    """Студент: ім'я, група та оцінки від 0 до 100."""

    name: str
    group: str = "КН-21"
    grades: list[int] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Перевірити ім'я, групу та оцінки."""
        for value in (self.name, self.group):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Ім'я та група мають бути непорожніми рядками")
        if not isinstance(self.grades, list):
            raise TypeError("Оцінки мають бути списком")
        for grade in self.grades:
            if isinstance(grade, bool) or not isinstance(grade, int):
                raise TypeError("Оцінка має бути цілим числом")
            if not 0 <= grade <= 100:
                raise ValueError("Оцінка має бути в межах 0-100")
