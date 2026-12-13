import pytest

from project.stack import Stack


def test_push_pop_peek():
    s = Stack()
    s.push(1); s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2 and s.pop() == 1


def test_empty():
    s = Stack()
    assert s.is_empty() and s.pop() is None and s.peek() is None and s.size() == 0


def test_invalid_and_independence():
    a, b = Stack(), Stack()
    a.push(5)
    assert b.is_empty()
    with pytest.raises(TypeError):
        a.push("x")
    with pytest.raises(TypeError):
        a.push(1.5)
