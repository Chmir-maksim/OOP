"""Винятки для типу Result."""


class ResultError(Exception):
    """Базовий виняток задачі 9.9."""


class UnwrapError(ResultError):
    """Спроба дістати значення з помилкового результату."""

    def __init__(self, error: object) -> None:
        """Зберегти вміст помилкового результату."""
        super().__init__(f"unwrap() для err: {error}")
        self.error = error


class DivisionByZeroError(ResultError):
    """Ділення на нуль."""

    def __init__(self, dividend: float, divisor: float) -> None:
        """Зберегти ділене та дільник."""
        super().__init__(f"Ділення на нуль: {dividend} / {divisor}")
        self.dividend = dividend
        self.divisor = divisor


class ParseIntError(ResultError):
    """Рядок не є цілим числом."""

    def __init__(self, value: object) -> None:
        """Зберегти значення, яке не вдалося розібрати."""
        super().__init__(f"Не ціле число: {value!r}")
        self.value = value
