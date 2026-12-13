"""Абстракції сервісу реєстрації."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from project.task_11_10.user import RegistrationRequest, User


class Validator(ABC):
    """Одне правило перевірки."""

    @abstractmethod
    def validate(self, request: "RegistrationRequest") -> str | None:
        """Повертає текст помилки або None."""


class UserRepository(ABC):
    """Сховище користувачів."""

    @abstractmethod
    def exists(self, username: str) -> bool:
        """Чи зайняте ім'я."""

    @abstractmethod
    def add(self, user: "User") -> None:
        """Додає користувача."""


class Notifier(ABC):
    """Відправник повідомлень."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Надсилає повідомлення."""


class PasswordHasher(ABC):
    """Хешувальник паролів."""

    @abstractmethod
    def hash(self, password: str) -> str:
        """Повертає хеш пароля."""
