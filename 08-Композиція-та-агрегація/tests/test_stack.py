"""Тести задачі 8.6."""

import pytest

from project.task_8_6.stack import Stack


def test_lifo() -> None:
    """Порядок «останній зайшов — перший вийшов»."""
    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2 and stack.size() == 2
    assert [stack.pop(), stack.pop()] == [2, 1]
    assert stack.size() == 0


@pytest.mark.parametrize("method", ["pop", "peek"])
def test_empty(method: str) -> None:
    """Порожній стек — RuntimeError."""
    with pytest.raises(RuntimeError):
        getattr(Stack(), method)()


def test_no_list_interface() -> None:
    """Стек не є списком і не має його методів."""
    stack = Stack()
    assert not isinstance(stack, list)
    for name in ("append", "insert", "sort"):
        assert not hasattr(stack, name)
    with pytest.raises(AttributeError):
        stack.extra = 1


def test_source_list_is_copied_and_invalid_source() -> None:
    """Зовнішній список не впливає на стек; неітероване значення відхиляється."""
    source = [1, 2]
    stack = Stack(source)
    source.clear()
    assert stack.size() == 2
    with pytest.raises(TypeError):
        Stack(5)
