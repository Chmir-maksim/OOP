"""Тести задачі 7.6."""

import pytest

from project.task_7_6.in_memory_repository import InMemoryRepository
from project.task_7_6.repository import Repository
from project.task_7_6.student import Student


def test_add_get_remove() -> None:
    """Звичайний цикл роботи з репозиторієм."""
    repo = InMemoryRepository()
    anna = Student(1, "Анна")
    repo.add(anna)
    assert repo.get(1) == anna
    assert repo.all() == [anna]
    repo.remove(1)
    assert repo.all() == []


def test_duplicate_id() -> None:
    """Дублікат id відхиляється, старий запис лишається."""
    repo = InMemoryRepository()
    repo.add(Student(1, "Анна"))
    with pytest.raises(ValueError):
        repo.add(Student(1, "Борис"))
    assert repo.get(1).name == "Анна"


def test_independent_state() -> None:
    """Репозиторії та повернуті списки незалежні."""
    first, second = InMemoryRepository(), InMemoryRepository()
    first.add(Student(1, "Анна"))
    first.all().clear()
    assert len(first.all()) == 1
    assert second.all() == []


def test_invalid_and_abstract() -> None:
    """Відсутній id, некоректні дані та пряме створення."""
    with pytest.raises(KeyError):
        InMemoryRepository().get(1)
    with pytest.raises(KeyError):
        InMemoryRepository().remove(1)
    with pytest.raises(TypeError):
        InMemoryRepository().add("Анна")
    with pytest.raises(ValueError):
        Student(0, "Анна")
    with pytest.raises(TypeError):
        Student("1", "Анна")
    with pytest.raises(TypeError):
        Repository()
