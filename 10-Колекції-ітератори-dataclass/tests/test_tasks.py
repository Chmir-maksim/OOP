"""Тести задачі 10.8."""

import pytest

from project.task_10_8.enums import Priority, Status
from project.task_10_8.task import Task
from project.task_10_8.task_utils import by_status, next_task


def test_advance() -> None:
    """todo -> doing -> done, далі помилка."""
    task = Task("Звіт")
    task.advance()
    assert task.status is Status.doing
    task.advance()
    assert task.status is Status.done
    with pytest.raises(ValueError):
        task.advance()


def test_by_status_and_next_task() -> None:
    """Виконане завдання не обирається навіть із високим пріоритетом."""
    done = Task("a", Priority.high, Status.done)
    low = Task("b", Priority.low)
    medium = Task("c", Priority.medium, Status.doing)
    tasks = [done, low, medium]
    assert by_status(tasks, Status.todo) == [low]
    assert next_task(tasks) is medium


def test_nothing_to_do() -> None:
    """Порожній список або все виконано."""
    assert next_task([]) is None
    assert next_task([Task("a", status=Status.done)]) is None
    assert by_status([], Status.done) == []


def test_invalid_data() -> None:
    """Некоректні поля та статус."""
    with pytest.raises(ValueError):
        Task(" ")
    with pytest.raises(TypeError):
        Task("a", 3)
    with pytest.raises(TypeError):
        Task("a", status="todo")
    with pytest.raises(TypeError):
        by_status([], "todo")
