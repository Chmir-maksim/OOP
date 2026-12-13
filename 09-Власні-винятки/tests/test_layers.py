"""Тести задачі 9.10."""

import pytest

from project.task_9_10.batch import process_all
from project.task_9_10.errors import (
    BatchError,
    LayerError,
    NotFoundError,
    UserNotFoundError,
)
from project.task_9_10.repository import Repository
from project.task_9_10.user_service import UserService


@pytest.fixture
def service() -> UserService:
    """Сервіс із двома користувачами."""
    return UserService(Repository({1: "Олена", 2: "Тарас"}))


def test_get_user(service: UserService) -> None:
    """Звичайний випадок."""
    assert service.get_user(1) == "Олена"


def test_repository_not_found() -> None:
    """Репозиторій кидає NotFoundError."""
    with pytest.raises(NotFoundError) as info:
        Repository().get(5)
    assert info.value.id == 5


def test_service_exception_chain(service: UserService) -> None:
    """Ланцюжок: UserNotFoundError <- NotFoundError <- KeyError."""
    with pytest.raises(UserNotFoundError) as info:
        service.get_user(99)
    assert info.value.user_id == 99
    assert isinstance(info.value.__cause__, NotFoundError)
    assert isinstance(info.value.__cause__.__cause__, KeyError)


def test_process_all_success(service: UserService) -> None:
    """Без помилок повертаються всі результати."""
    assert process_all([1, 2], service.get_user) == ["Олена", "Тарас"]


def test_process_all_empty() -> None:
    """Граничний випадок: порожній список."""
    assert process_all([], str) == []


def test_process_all_collects_errors(service: UserService) -> None:
    """Обробляються всі елементи, помилки збираються."""
    seen: list[int] = []

    def fetch(user_id: int) -> str:
        """Запам'ятати елемент і отримати користувача."""
        seen.append(user_id)
        return service.get_user(user_id)

    with pytest.raises(LayerError) as info:
        process_all([7, 1, 8], fetch)
    error = info.value
    assert isinstance(error, BatchError)
    assert seen == [7, 1, 8]
    assert error.failed_items == [7, 8]
    assert [type(e) for e in error.errors] == [UserNotFoundError, UserNotFoundError]
