"""Сервісний шар."""

from project.task_9_10.errors import NotFoundError, UserNotFoundError
from project.task_9_10.repository import Repository


class UserService:
    """Робота з користувачами поверх репозиторію."""

    def __init__(self, repository: Repository) -> None:
        """Отримати репозиторій ззовні."""
        self.repository = repository

    def get_user(self, user_id: int) -> str:
        """Повернути ім'я користувача або кинути UserNotFoundError."""
        try:
            return self.repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error
