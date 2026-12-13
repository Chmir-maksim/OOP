"""Доставка електронною поштою."""

import smtplib
from collections.abc import Callable
from email.message import EmailMessage

from project.task_8_7.transport import Transport


class SmtpTransport(Transport):
    """SMTP-реалізація Transport (залежність від SMTP-клієнта)."""

    def __init__(
        self,
        host: str,
        port: int = 25,
        sender: str = "noreply@example.com",
        smtp_factory: Callable[[str, int], smtplib.SMTP] = smtplib.SMTP,
    ) -> None:
        """Запам'ятати параметри сервера; з'єднання відкривається під час send."""
        if not isinstance(host, str) or not isinstance(sender, str):
            raise TypeError("Хост і відправник мають бути рядками")
        if isinstance(port, bool) or not isinstance(port, int):
            raise TypeError("Порт має бути цілим числом")
        if not host.strip() or not sender.strip():
            raise ValueError("Хост і відправник не можуть бути порожніми")
        if not 1 <= port <= 65535:
            raise ValueError("Порт має бути в межах 1..65535")
        self._host = host
        self._port = port
        self._sender = sender
        self._smtp_factory = smtp_factory

    def send(self, recipient: str, message: str) -> None:
        """Надіслати лист через SMTP-сервер."""
        self._check(recipient, message)
        email = EmailMessage()
        email["From"] = self._sender
        email["To"] = recipient
        email["Subject"] = "Сповіщення"
        email.set_content(message)
        with self._smtp_factory(self._host, self._port) as server:
            server.send_message(email)
