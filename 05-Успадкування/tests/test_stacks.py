"""Тести задачі 5.9."""

import pytest

from project.task_5_9.counting_stack import CountingStack
from project.task_5_9.limited_stack import LimitedStack
from project.task_5_9.stack import Stack
from project.task_5_9.stack_overflow_error import StackOverflowError


def test_lifo() -> None:
    """Останній доданий елемент знімається першим."""
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert [stack.pop(), stack.pop()] == [2, 1]
    assert stack.is_empty()


def test_limited_overflow() -> None:
    """Переповнення кидає виняток і не змінює стек."""
    stack = LimitedStack(1)
    stack.push("a")
    with pytest.raises(StackOverflowError):
        stack.push("b")
    assert len(stack) == 1 and stack.peek() == "a"
    assert isinstance(stack, Stack)
    with pytest.raises(StackOverflowError):
        LimitedStack(0).push(1)


def test_counting() -> None:
    """Лічильник рахує всі виклики push і незалежний між об'єктами."""
    first, second = CountingStack(), CountingStack()
    first.push(1)
    first.pop()
    with pytest.raises(ValueError):
        first.push(None)
    assert first.push_count == 2
    assert second.push_count == 0
    assert isinstance(first, Stack)


def test_invalid_data() -> None:
    """Порожній стек та некоректна межа."""
    with pytest.raises(IndexError):
        Stack().pop()
    with pytest.raises(IndexError):
        Stack().peek()
    with pytest.raises(ValueError):
        LimitedStack(-1)
    with pytest.raises(TypeError):
        LimitedStack(1.5)  # type: ignore[arg-type]
