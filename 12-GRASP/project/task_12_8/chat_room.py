"""Чат-кімната (задача 12.8)."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from project.task_12_8.chat_user import ChatUser


class ChatRoom:
    """Посередник між користувачами чату.

    GRASP: Indirection. Користувачі спілкуються лише через кімнату й не мають
    посилань один на одного.
    """

    def __init__(self) -> None:
        """Створити порожню кімнату."""
        self._users: list[ChatUser] = []

    def add(self, user: ChatUser) -> None:
        """Додати учасника (викликається з ChatUser.join)."""
        self._users.append(user)

    def remove(self, user: ChatUser) -> None:
        """Прибрати учасника (викликається з ChatUser.leave)."""
        self._users.remove(user)

    def broadcast(self, sender: ChatUser, message: str) -> None:
        """Надіслати повідомлення всім, крім відправника."""
        if sender not in self._users:
            raise RuntimeError("Відправник не в кімнаті")
        for user in self._users:
            if user is not sender:
                user.receive(message)
