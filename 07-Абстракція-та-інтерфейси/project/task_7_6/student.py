"""Сутність «студент»."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Незмінний студент з унікальним id та ім'ям."""

    id: int
    name: str

    def __post_init__(self) -> None:
        """Перевірити типи та значення полів."""
        if isinstance(self.id, bool) or not isinstance(self.id, int):
            raise TypeError("id має бути цілим числом")
        if not isinstance(self.name, str):
            raise TypeError("Ім'я має бути рядком")
        if self.id <= 0 or not self.name.strip():
            raise ValueError("id має бути додатним, а ім'я — непорожнім")
