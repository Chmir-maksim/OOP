"""Тести задачі 8.7."""

from email.message import EmailMessage

import pytest

from project.task_8_7.fake_transport import FakeTransport
from project.task_8_7.notifier import Notifier
from project.task_8_7.smtp_transport import SmtpTransport
from project.task_8_7.transport import Transport


class StubSmtp:
    """Замінник SMTP-клієнта без мережі."""

    sent: list[EmailMessage] = []

    def __init__(self, host: str, port: int) -> None:
        """Ігнорувати параметри з'єднання."""

    def __enter__(self) -> "StubSmtp":
        """Увійти в контекст."""
        return self

    def __exit__(self, *args: object) -> None:
        """Вийти з контексту."""

    def send_message(self, message: EmailMessage) -> None:
        """Запам'ятати лист."""
        self.sent.append(message)


def test_message_reaches_fake() -> None:
    """Сповіщення потрапляє до FakeTransport."""
    fake = FakeTransport()
    Notifier(fake).notify("user@example.com", "Привіт")
    assert fake.messages == (("user@example.com", "Привіт"),)


def test_independent_and_empty() -> None:
    """Нові транспорти порожні та незалежні."""
    first, second = FakeTransport(), FakeTransport()
    Notifier(first).notify("a", "b")
    assert second.messages == ()


@pytest.mark.parametrize(
    "recipient, message, error",
    [
        ("", "x", ValueError),
        ("a", "  ", ValueError),
        ("a\nBcc: b", "x", ValueError),
        (None, "x", TypeError),
    ],
)
def test_invalid_data(recipient: object, message: str, error: type[Exception]) -> None:
    """Некоректні дані не потрапляють у журнал."""
    fake = FakeTransport()
    with pytest.raises(error):
        Notifier(fake).notify(recipient, message)
    assert fake.messages == ()


def test_invalid_dependencies() -> None:
    """Потрібна реалізація Transport; інтерфейс не створюється."""
    with pytest.raises(TypeError):
        Notifier(object())
    with pytest.raises(TypeError):
        Transport()
    with pytest.raises(ValueError):
        SmtpTransport("localhost", 0)


def test_smtp_transport_without_network() -> None:
    """SmtpTransport формує лист і передає клієнту."""
    StubSmtp.sent.clear()
    Notifier(SmtpTransport("localhost", smtp_factory=StubSmtp)).notify(
        "user@example.com", "Привіт"
    )
    assert StubSmtp.sent[0]["To"] == "user@example.com"
    assert StubSmtp.sent[0].get_content().strip() == "Привіт"
