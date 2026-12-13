"""Тип Result: успіх або помилка як значення."""

from collections.abc import Callable
from typing import Generic, TypeVar

from project.task_9_9.errors import UnwrapError

T = TypeVar("T")
U = TypeVar("U")


class Result(Generic[T]):
    """Результат операції. Створюється через ok() або err()."""

    def __init__(self, is_ok: bool, value: T | None, error: object) -> None:
        """Внутрішній конструктор."""
        self._is_ok = is_ok
        self._value = value
        self._error = error

    @classmethod
    def ok(cls, value: T) -> "Result[T]":
        """Успішний результат."""
        return cls(True, value, None)

    @classmethod
    def err(cls, error: object) -> "Result[T]":
        """Помилковий результат."""
        return cls(False, None, error)

    def is_ok(self) -> bool:
        """Чи успішний результат."""
        return self._is_ok

    def map(self, fn: Callable[[T], U]) -> "Result[U]":
        """Застосувати fn до значення; помилку передати без змін."""
        if self._is_ok:
            return Result.ok(fn(self._value))  # type: ignore[arg-type]
        return Result.err(self._error)

    def unwrap(self) -> T:
        """Повернути значення або кинути UnwrapError."""
        if self._is_ok:
            return self._value  # type: ignore[return-value]
        cause = self._error if isinstance(self._error, BaseException) else None
        raise UnwrapError(self._error) from cause

    def unwrap_or(self, default: T) -> T:
        """Повернути значення або default."""
        if self._is_ok:
            return self._value  # type: ignore[return-value]
        return default
