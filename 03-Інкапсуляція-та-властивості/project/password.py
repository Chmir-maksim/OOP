"""Задача 3.4: пароль, що зберігається як хеш."""
from __future__ import annotations

import hashlib
import hmac
import os

MIN_LENGTH: int = 8


class Password:
    """Зберігає сіль і хеш пароля; відновити сам пароль неможливо."""

    def __init__(self, initial: str) -> None:
        """Створює об'єкт із початковим паролем (мін. 8 символів)."""
        self._salt: bytes = b""
        self._hash: bytes = b""
        self.set(initial)

    @staticmethod
    def _make_hash(password: str, salt: bytes) -> bytes:
        """Обчислює PBKDF2-HMAC-SHA256 хеш пароля із сіллю."""
        return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)

    def set(self, new: str) -> None:
        """Встановлює новий пароль (мін. 8 символів), зберігаючи лише хеш."""
        if not isinstance(new, str) or len(new) < MIN_LENGTH:
            raise ValueError(f"Пароль має містити щонайменше {MIN_LENGTH} символів")
        self._salt = os.urandom(16)
        self._hash = self._make_hash(new, self._salt)

    def check(self, candidate: str) -> bool:
        """Перевіряє, чи кандидат збігається зі збереженим паролем."""
        if not isinstance(candidate, str):
            return False
        return hmac.compare_digest(self._hash, self._make_hash(candidate, self._salt))
