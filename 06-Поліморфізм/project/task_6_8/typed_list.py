"""Список з елементами одного типу."""

from collections.abc import Iterable, MutableSequence


class TypedList[T](MutableSequence[T]):
    """Список, що приймає лише екземпляри заданого типу та його нащадків.

    MutableSequence будує append, extend та += через insert і
    __setitem__, тому перевірку типу обійти не можна.
    """

    def __init__(self, item_type: type[T], items: Iterable[T] = ()) -> None:
        """Запам'ятати тип і додати початкові елементи."""
        if not isinstance(item_type, type):
            raise TypeError("item_type має бути типом")
        self.item_type: type[T] = item_type
        self._items: list[T] = []
        self.extend(items)

    def _check(self, value: T) -> T:
        """Перевірити тип елемента."""
        if not isinstance(value, self.item_type):
            raise TypeError(f"Очікується {self.item_type.__name__}")
        return value

    def __getitem__(self, index: int | slice) -> T | list[T]:
        """Отримати елемент або зріз."""
        return self._items[index]

    def __setitem__(self, index: int | slice, value: T | Iterable[T]) -> None:
        """Замінити елемент або зріз з перевіркою типу."""
        if isinstance(index, slice):
            self._items[index] = [self._check(item) for item in value]
        else:
            self._items[index] = self._check(value)

    def __delitem__(self, index: int | slice) -> None:
        """Видалити елемент або зріз."""
        del self._items[index]

    def __len__(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def insert(self, index: int, value: T) -> None:
        """Вставити елемент з перевіркою типу."""
        self._items.insert(index, self._check(value))
