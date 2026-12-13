"""Дані користувача та хешування пароля."""

import hashlib
import os
from dataclasses import dataclass, field

from project.task_11_10.abstractions import PasswordHasher


@dataclass(frozen=True)
class RegistrationRequest:
    """Дані з форми реєстрації; пароль не потрапляє в repr."""

    username: str
    email: str
    password: str = field(repr=False)

    def __post_init__(self) -> None:
        """Перевіряє типи (вміст перевіряють валідатори)."""
        for value in (self.username, self.email, self.password):
            if not isinstance(value, str):
                raise TypeError("Поля реєстрації мають бути рядками")


@dataclass(frozen=True)
class User:
    """Збережений користувач."""

    username: str
    email: str
    password_hash: str = field(repr=False)


class Pbkdf2Hasher(PasswordHasher):
    """Хешування PBKDF2 із випадковою сіллю."""

    def hash(self, password: str) -> str:
        """Повертає «сіль$хеш»."""
        salt = os.urandom(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 600_000)
        return f"{salt.hex()}${digest.hex()}"
