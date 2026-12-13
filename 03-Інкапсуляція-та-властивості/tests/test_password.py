"""Тести для Password."""
import pytest

from project.password import Password


def test_check_correct_and_wrong():
    """Правильний пароль проходить, неправильний — ні."""
    p = Password("secret123")
    assert p.check("secret123")
    assert not p.check("secret124")


def test_set_changes_password():
    """Після set діє лише новий пароль; межа довжини 8 дозволена."""
    p = Password("secret123")
    p.set("12345678")
    assert p.check("12345678")
    assert not p.check("secret123")


def test_too_short():
    """Короткий пароль відхиляється."""
    with pytest.raises(ValueError):
        Password("short")
    p = Password("secret123")
    with pytest.raises(ValueError):
        p.set("1234567")


def test_plain_password_not_stored():
    """Відкритий пароль не зберігається в атрибутах."""
    p = Password("secret123")
    for value in vars(p).values():
        assert value != "secret123"
        assert b"secret123" not in (value if isinstance(value, bytes) else b"")
