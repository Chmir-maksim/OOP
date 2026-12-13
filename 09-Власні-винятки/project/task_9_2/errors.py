"""Винятки перевірки даних."""


class ValidationError(Exception):
    """Некоректне значення поля."""

    def __init__(self, field: str, message: str) -> None:
        """Зберегти назву поля та опис проблеми."""
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message
