"""Задача 2.5: конфігурація."""
from typing import Any, Optional


class Config:
    """Налаштування: значення за замовчуванням у класі, власні — в екземплярі."""

    defaults: dict[str, Any] = {"theme": "light", "language": "uk", "font_size": 12}

    def __init__(self, settings: Optional[dict[str, Any]] = None) -> None:
        """Створює конфігурацію; передані налаштування копіюються."""
        if settings is not None and not isinstance(settings, dict):
            raise TypeError("settings має бути словником")
        self.settings: dict[str, Any] = dict(settings) if settings else {}

    def get(self, key: str) -> Any:
        """Значення екземпляра, інакше значення за замовчуванням; KeyError, якщо немає."""
        if key in self.settings:
            return self.settings[key]
        if key in Config.defaults:
            return Config.defaults[key]
        raise KeyError(key)

    def set(self, key: str, value: Any) -> None:
        """Встановлює налаштування лише для цього екземпляра."""
        if not isinstance(key, str) or not key:
            raise ValueError("key має бути непорожнім рядком")
        self.settings[key] = value
