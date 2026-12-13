"""Тести задачі 9.7."""

import pytest

from project.task_9_7.contracts import ensures
from project.task_9_7.errors import ContractError
from project.task_9_7.isqrt import isqrt
from project.task_9_7.stack import Stack


@pytest.mark.parametrize(
    "n, root", [(0, 0), (1, 1), (2, 1), (15, 3), (16, 4), (17, 4), (10**30, 10**15)]
)
def test_isqrt(n: int, root: int) -> None:
    """Звичайні та граничні значення."""
    assert isqrt(n) == root


@pytest.mark.parametrize("n", [-1, 2.5, "4"])
def test_isqrt_precondition(n: object) -> None:
    """Некоректний аргумент порушує передумову."""
    with pytest.raises(ContractError) as info:
        isqrt(n)  # type: ignore[arg-type]
    assert info.value.kind == "передумова"
    assert info.value.function == "isqrt"


def test_stack_pop() -> None:
    """pop повертає елементи у зворотному порядку."""
    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    assert [stack.pop(), stack.pop()] == [2, 1]


def test_empty_stack_pop() -> None:
    """pop з порожнього стека порушує передумову."""
    with pytest.raises(ContractError) as info:
        Stack().pop()
    assert info.value.message == "стек порожній"


def test_postcondition_violation() -> None:
    """ensures ловить неправильний результат."""

    @ensures(lambda result, x: result > x, "результат має бути більшим")
    def broken(x: int) -> int:
        """Навмисно неправильна функція."""
        return x

    with pytest.raises(ContractError) as info:
        broken(5)
    assert info.value.kind == "післяумова"
    assert broken.__name__ == "broken"
