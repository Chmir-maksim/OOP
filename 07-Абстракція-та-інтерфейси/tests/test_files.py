"""Тести задачі 7.10."""

import pytest

from project.task_7_10.copy_file import copy
from project.task_7_10.memory_file import MemoryFile
from project.task_7_10.read_only_file import ReadOnlyFile
from project.task_7_10.readable import Readable
from project.task_7_10.writable import Writable


def test_copy() -> None:
    """Копіювання з файлу лише для читання у файл у пам'яті."""
    dst = MemoryFile()
    copy(ReadOnlyFile("дані"), dst)
    assert dst.read() == "дані"


def test_empty_and_independent() -> None:
    """Порожнє джерело та незалежність стану після копіювання."""
    src, dst = MemoryFile(), MemoryFile("x")
    copy(src, dst)
    assert dst.read() == "x"
    src.write("new")
    assert dst.read() == "x"


def test_wrong_types() -> None:
    """Невідповідне джерело або ціль — TypeError."""
    with pytest.raises(TypeError):
        copy("текст", MemoryFile())
    with pytest.raises(TypeError):
        copy(MemoryFile(), ReadOnlyFile(""))


def test_invalid_data_and_abstract() -> None:
    """Нерядкові дані та пряме створення інтерфейсів."""
    with pytest.raises(TypeError):
        MemoryFile().write(1)
    with pytest.raises(TypeError):
        ReadOnlyFile(None)
    with pytest.raises(TypeError):
        Readable()
    with pytest.raises(TypeError):
        Writable()
