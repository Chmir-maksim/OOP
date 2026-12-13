"""Тестовий транспорт."""

from project.task_8_7.transport import Transport


class FakeTransport(Transport):
    """Реалізація Transport для тестів (залежність-замінник)."""

    def __init__(self) -> None:
        """Створити порожній журнал."""
        self._messages: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Запам'ятати повідомлення замість надсилання."""
        self._check(recipient, message)
        self._messages.append((recipient, message))

    @property
    def messages(self) -> tuple[tuple[str, str], ...]:
        """Пари (отримувач, текст), лише для читання."""
        return tuple(self._messages)
