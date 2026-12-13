"""Тести задачі 6.2."""

import pytest

from project.task_6_2.broadcast import broadcast
from project.task_6_2.email_notifier import EmailNotifier
from project.task_6_2.push_notifier import PushNotifier
from project.task_6_2.sms_notifier import SmsNotifier


def test_broadcast() -> None:
    """Кожен канал оформлює повідомлення по-своєму."""
    result = broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()], "Оля", "Привіт")
    assert result == ["Email для Оля: Привіт", "SMS для Оля: Привіт", "Push для Оля: Привіт"]
    assert broadcast([], "Оля", "Привіт") == []


@pytest.mark.parametrize("length, expected", [(19, 19), (20, 20), (21, 20)])
def test_sms_limit(length: int, expected: int) -> None:
    """SMS обрізає текст до 20 символів."""
    message = SmsNotifier().send("Оля", "я" * length)
    assert message == "SMS для Оля: " + "я" * expected


def test_independent_history() -> None:
    """Історії різних об'єктів не пов'язані."""
    first, second = EmailNotifier(), EmailNotifier()
    first.send("Оля", "Привіт")
    first.history.clear()
    assert len(first.history) == 1
    assert second.history == []


def test_bad_data() -> None:
    """Некоректні дані відхиляються без часткового надсилання."""
    email = EmailNotifier()
    with pytest.raises(ValueError):
        email.send("Оля", "  ")
    with pytest.raises(TypeError):
        email.send(None, "Привіт")
    with pytest.raises(TypeError):
        broadcast([email, object()], "Оля", "Привіт")
    assert email.history == []
