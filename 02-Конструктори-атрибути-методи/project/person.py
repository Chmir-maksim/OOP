"""Задача 2.8: особа."""


class Person:
    """Особа з іменем та прізвищем."""

    def __init__(self, first_name: str, last_name: str) -> None:
        """Створює особу (імена не можуть бути порожніми)."""
        for name, v in (("first_name", first_name), ("last_name", last_name)):
            if not isinstance(v, str) or not v.strip():
                raise ValueError(f"{name} не може бути порожнім")
        self.first_name: str = first_name.strip()
        self.last_name: str = last_name.strip()

    @classmethod
    def from_full_name(cls, full_name: str) -> "Person":
        """Створює особу з рядка «Ім'я Прізвище»."""
        if not isinstance(full_name, str):
            raise TypeError("full_name має бути рядком")
        parts = full_name.split()
        if len(parts) != 2:
            raise ValueError("очікується рівно два слова: «Ім'я Прізвище»")
        return cls(*parts)

    def full_name(self) -> str:
        """Повне ім'я."""
        return f"{self.first_name} {self.last_name}"

    def initials(self) -> str:
        """Ініціали, наприклад «І.К.»."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."
