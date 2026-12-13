"""Тести задачі 12.8."""

import pytest

from project.task_12_8.chat_room import ChatRoom
from project.task_12_8.chat_user import ChatUser


@pytest.fixture
def chat() -> tuple[ChatRoom, ChatUser, ChatUser, ChatUser]:
    """Кімната з трьома учасниками."""
    room = ChatRoom()
    users = ChatUser("Оля"), ChatUser("Іван"), ChatUser("Петро")
    for user in users:
        user.join(room)
    return room, *users


def test_broadcast_except_sender(chat) -> None:
    """Повідомлення отримують усі, крім відправника."""
    _, olia, ivan, petro = chat
    olia.say("Привіт")
    assert ivan.inbox() == ("Оля: Привіт",)
    assert petro.inbox() == ("Оля: Привіт",)
    assert olia.inbox() == ()


def test_silence_after_leave(chat) -> None:
    """Після leave повідомлення не надходять."""
    _, olia, ivan, petro = chat
    ivan.leave()
    olia.say("Ти тут?")
    assert ivan.inbox() == ()
    assert petro.inbox() == ("Оля: Ти тут?",)
    with pytest.raises(RuntimeError):
        ivan.say("Ні")


def test_errors(chat) -> None:
    """Дії поза кімнатою та подвійний вхід."""
    room, olia, _, _ = chat
    stranger = ChatUser("Хтось")
    with pytest.raises(RuntimeError):
        stranger.say("Агов")
    with pytest.raises(RuntimeError):
        stranger.leave()
    with pytest.raises(RuntimeError):
        olia.join(room)
    with pytest.raises(RuntimeError):
        room.broadcast(stranger, "обхід")
