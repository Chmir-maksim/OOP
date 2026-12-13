"""Обгортка, що рахує операції зі сховищем."""

from typing import Any

from project.task_7_3.storage import Storage


class CountingStorage(Storage):
    """Делегує роботу іншому сховищу та рахує виклики."""

    def __init__(self, inner: Storage) -> None:
        """Обгорнути будь-яку реалізацію Storage."""
        if not isinstance(inner, Storage):
            raise TypeError("Очікується реалізація Storage")
        self._inner = inner
        self._counts = {"save": 0, "load": 0, "delete": 0, "keys": 0}

    @property
    def counts(self) -> dict[str, int]:
        """Повернути копію лічильників (рахуються всі спроби викликів)."""
        return dict(self._counts)

    def save(self, key: str, value: Any) -> None:
        """Порахувати та зберегти значення."""
        self._counts["save"] += 1
        self._inner.save(key, value)

    def load(self, key: str) -> Any:
        """Порахувати та завантажити значення."""
        self._counts["load"] += 1
        return self._inner.load(key)

    def delete(self, key: str) -> None:
        """Порахувати та видалити ключ."""
        self._counts["delete"] += 1
        self._inner.delete(key)

    def keys(self) -> list[str]:
        """Порахувати та повернути ключі."""
        self._counts["keys"] += 1
        return self._inner.keys()
