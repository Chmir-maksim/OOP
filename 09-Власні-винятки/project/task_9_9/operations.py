"""Операції, що повертають Result замість винятку."""

from project.task_9_9.errors import DivisionByZeroError, ParseIntError
from project.task_9_9.result import Result


def safe_div(a: float, b: float) -> Result[float]:
    """Поділити a на b; для b == 0 повернути err."""
    if b == 0:
        return Result.err(DivisionByZeroError(a, b))
    return Result.ok(a / b)


def parse_int(s: str) -> Result[int]:
    """Розібрати ціле число з рядка."""
    if not isinstance(s, str):
        return Result.err(ParseIntError(s))
    try:
        return Result.ok(int(s))
    except ValueError:
        return Result.err(ParseIntError(s))
