"""Тести задачі 7.3."""

import pytest

from project.task_7_3.backup import backup
from project.task_7_3.counting_storage import CountingStorage
from project.task_7_3.memory_storage import MemoryStorage
from project.task_7_3.storage import Storage


def test_backup_and_counts() -> None:
    """Копіювання працює між різними реалізаціями та рахується."""
    src, dst = MemoryStorage(), CountingStorage(MemoryStorage())
    src.save("a", [1])
    src.save("b", 2)
    assert backup(src, dst) == 2
    assert dst.counts["save"] == 2
    assert dst.load("a") == [1]


def test_empty_backup_and_independence() -> None:
    """Порожнє джерело та незалежні копії значень."""
    src, dst = MemoryStorage(), MemoryStorage()
    assert backup(src, dst) == 0
    src.save("a", [1])
    backup(src, dst)
    dst.load("a").append(2)
    src.save("a", [9])
    assert dst.load("a") == [1]


@pytest.mark.parametrize("method", ["load", "delete"])
def test_missing_key(method: str) -> None:
    """Відсутній ключ — KeyError."""
    with pytest.raises(KeyError):
        getattr(MemoryStorage(), method)("немає")


def test_invalid_and_abstract() -> None:
    """Некоректні аргументи та пряме створення Storage."""
    with pytest.raises(ValueError):
        MemoryStorage().save("", 1)
    with pytest.raises(TypeError):
        MemoryStorage().save(1, 1)
    with pytest.raises(TypeError):
        backup(MemoryStorage(), {})
    with pytest.raises(TypeError):
        CountingStorage({})
    with pytest.raises(TypeError):
        Storage()
