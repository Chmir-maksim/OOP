"""Користувач чату (задача 12.8)."""

from project.task_12_8.chat_room import ChatRoom


class ChatUser:
    """Учасник чату.

    GRASP: Low Coupling. Знає лише свою кімнату, а інших користувачів - ні.
    """

    def __init__(self, name: str) -> None:
        """Створити користувача поза кімнатою."""
        self._name = name
        self._room: ChatRoom | None = None
        self._inbox: list[str] = []

    def join(self, room: ChatRoom) -> None:
        """Увійти до кімнати; якщо вже в кімнаті -> RuntimeError."""
        if self._room is not None:
            raise RuntimeError("Спершу вийдіть із поточної кімнати")
        room.add(self)
        self._room = room

    def leave(self) -> None:
        """Вийти з кімнати; поза кімнатою -> RuntimeError."""
        self._current_room().remove(self)
        self._room = None

    def say(self, text: str) -> None:
        """Написати в кімнату; поза кімнатою -> RuntimeError."""
        self._current_room().broadcast(self, f"{self._name}: {text}")

    def receive(self, message: str) -> None:
        """Прийняти повідомлення від кімнати."""
        self._inbox.append(message)

    def inbox(self) -> tuple[str, ...]:
        """Повернути отримані повідомлення."""
        return tuple(self._inbox)

    def _current_room(self) -> ChatRoom:
        """Повернути поточну кімнату або кинути RuntimeError."""
        if self._room is None:
            raise RuntimeError("Користувач не в кімнаті")
        return self._room
