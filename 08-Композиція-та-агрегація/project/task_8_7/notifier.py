"""Сервіс сповіщень."""

from project.task_8_7.transport import Transport


class Notifier:
    """Надсилає сповіщення (залежність: Transport впроваджується ззовні)."""

    def __init__(self, transport: Transport) -> None:
        """Отримати готовий транспорт."""
        if not isinstance(transport, Transport):
            raise TypeError("Очікується реалізація Transport")
        self._transport = transport

    def notify(self, recipient: str, message: str) -> None:
        """Передати сповіщення транспорту."""
        self._transport.send(recipient, message)
