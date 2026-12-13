"""Задача 1.3: лічильник."""


class Counter:
    """Лічильник, що починається з нуля і не опускається нижче 0."""

    def __init__(self) -> None:
        self._value: int = 0

    def increment(self) -> None:
        """Збільшує значення на 1."""
        self._value += 1

    def decrement(self) -> None:
        """Зменшує значення на 1, але не нижче 0."""
        if self._value > 0:
            self._value -= 1

    def reset(self) -> None:
        """Скидає лічильник у 0."""
        self._value = 0

    def value(self) -> int:
        """Поточне значення."""
        return self._value
