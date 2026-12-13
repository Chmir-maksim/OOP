"""Базовий сповіщувач."""

from abc import ABC, abstractmethod


def check_text(value: str, label: str) -> str:
    """Перевірити, що значення є непорожнім рядком."""
    if not isinstance(value, str):
        raise TypeError(f"{label}: очікується рядок")
    if not value.strip():
        raise ValueError(f"{label}: рядок не може бути порожнім")
    return value


class Notifier(ABC):
    """Спільний інтерфейс сповіщувачів із власною історією."""

    def __init__(self) -> None:
        """Створити порожню історію надсилань."""
        self._history: list[str] = []

    @property
    def history(self) -> list[str]:
        """Копія історії надісланих повідомлень."""
        return list(self._history)

    def send(self, to: str, text: str) -> str:
        """Перевірити дані, сформувати повідомлення та запам'ятати його."""
        check_text(to, "Отримувач")
        check_text(text, "Текст")
        message = self._format(to, text)
        self._history.append(message)
        return message

    @abstractmethod
    def _format(self, to: str, text: str) -> str:
        """Оформити повідомлення для конкретного каналу."""
