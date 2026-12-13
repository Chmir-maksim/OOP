"""Декоратори перевірки контрактів."""

from collections.abc import Callable
from functools import wraps
from typing import Any, ParamSpec, TypeVar

from project.task_9_7.errors import ContractError

P = ParamSpec("P")
R = TypeVar("R")


def requires(
    pred: Callable[..., bool], msg: str
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Передумова: pred отримує ті самі аргументи, що й функція."""

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        """Обгорнути функцію перевіркою до виклику."""

        @wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Перевірити передумову та викликати функцію."""
            if not pred(*args, **kwargs):
                raise ContractError(msg, "передумова", fn.__qualname__)
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(
    pred: Callable[..., bool], msg: str
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Післяумова: pred отримує результат, а далі аргументи функції."""

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        """Обгорнути функцію перевіркою після виклику."""

        @wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Викликати функцію та перевірити результат."""
            result: Any = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError(msg, "післяумова", fn.__qualname__)
            return result

        return wrapper

    return decorator
