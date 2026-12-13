"""Ліниві генератори.

Функції з параметрами спершу перевіряють аргументи (помилка виникає одразу
під час виклику), а потім повертають генератор. До першого обходу з
джерела не читається жодного елемента.
"""

from collections import deque
from collections.abc import Iterable, Iterator
from itertools import count
from typing import TypeVar

T = TypeVar("T")


def _check_int(value: int, name: str, minimum: int) -> None:
    """Переконатися, що value - ціле число не менше за minimum."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} має бути цілим числом")
    if value < minimum:
        raise ValueError(f"{name} має бути не менше {minimum}")


def _check_iterable(value: object) -> None:
    """Переконатися, що об'єкт можна обійти (не читаючи його)."""
    if not isinstance(value, Iterable):
        raise TypeError("Потрібен ітерований об'єкт")


def chunks(seq: Iterable[T], n: int) -> Iterator[list[T]]:
    """Ділити на порції по n елементів; остання може бути коротшою."""
    _check_iterable(seq)
    _check_int(n, "n", 1)

    def generate() -> Iterator[list[T]]:
        """Накопичувати лише поточну порцію."""
        chunk: list[T] = []
        for item in seq:
            chunk.append(item)
            if len(chunk) == n:
                yield chunk
                chunk = []
        if chunk:
            yield chunk

    return generate()


def windows(seq: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    """Ковзні вікна довжиною k. Якщо елементів менше за k, вікон немає."""
    _check_iterable(seq)
    _check_int(k, "k", 1)

    def generate() -> Iterator[tuple[T, ...]]:
        """Тримати в пам'яті лише останні k елементів."""
        window: deque[T] = deque(maxlen=k)
        for item in seq:
            window.append(item)
            if len(window) == k:
                yield tuple(window)

    return generate()


def take(iterable: Iterable[T], n: int) -> Iterator[T]:
    """Перші n елементів; із джерела не читається нічого зайвого."""
    _check_iterable(iterable)
    _check_int(n, "n", 0)

    def generate() -> Iterator[T]:
        """Зупинитися одразу після n-го елемента."""
        if n == 0:
            return
        for index, item in enumerate(iterable, start=1):
            yield item
            if index == n:
                return

    return generate()


def primes() -> Iterator[int]:
    """Нескінченна послідовність простих чисел (поступове решето)."""
    composites: dict[int, int] = {}  # складене число -> крок його дільника
    for number in count(2):
        step = composites.pop(number, None)
        if step is None:
            yield number
            composites[number * number] = number
        else:
            multiple = number + step
            while multiple in composites:
                multiple += step
            composites[multiple] = step
