"""Правила перевірки."""

import re

from project.task_11_10.abstractions import Validator
from project.task_11_10.user import RegistrationRequest


class UsernameValidator(Validator):
    """3–20 літер, цифр або «_»."""

    def validate(self, request: RegistrationRequest) -> str | None:
        """Перевіряє ім'я."""
        if re.fullmatch(r"\w{3,20}", request.username):
            return None
        return "Некоректне ім'я користувача"


class EmailValidator(Validator):
    """Проста перевірка вигляду пошти."""

    def validate(self, request: RegistrationRequest) -> str | None:
        """Перевіряє пошту."""
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", request.email):
            return None
        return "Некоректна пошта"


class PasswordLengthValidator(Validator):
    """Мінімальна довжина пароля."""

    def __init__(self, minimum: int = 8) -> None:
        """Задає мінімум."""
        if isinstance(minimum, bool) or not isinstance(minimum, int) or minimum < 1:
            raise ValueError("minimum: очікується додатне ціле число")
        self._minimum = minimum

    def validate(self, request: RegistrationRequest) -> str | None:
        """Перевіряє довжину."""
        if len(request.password) >= self._minimum:
            return None
        return f"Пароль коротший за {self._minimum} символів"
