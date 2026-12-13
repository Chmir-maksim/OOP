"""Винятки конфігурації."""


class ConfigError(Exception):
    """Помилка конфігурації."""

    def __init__(self, key: str, reason: str, value: object = None) -> None:
        """Зберегти ключ, причину та некоректне значення."""
        super().__init__(f"Конфігурація, ключ '{key}': {reason}")
        self.key = key
        self.reason = reason
        self.value = value
