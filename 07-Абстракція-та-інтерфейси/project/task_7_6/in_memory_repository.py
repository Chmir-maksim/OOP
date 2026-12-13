"""Репозиторій студентів у пам'яті."""

from project.task_7_6.repository import Repository
from project.task_7_6.student import Student


class InMemoryRepository(Repository[Student]):
    """Зберігає студентів у словнику за id."""

    def __init__(self) -> None:
        """Створити порожній репозиторій."""
        self._items: dict[int, Student] = {}

    @staticmethod
    def _check_id(id: int) -> None:
        """Перевірити тип id."""
        if isinstance(id, bool) or not isinstance(id, int):
            raise TypeError("id має бути цілим числом")

    def add(self, entity: Student) -> None:
        """Додати студента; дублікат id спричиняє ValueError."""
        if not isinstance(entity, Student):
            raise TypeError("Очікується Student")
        if entity.id in self._items:
            raise ValueError(f"Студент з id={entity.id} вже існує")
        self._items[entity.id] = entity

    def get(self, id: int) -> Student:
        """Повернути студента за id."""
        self._check_id(id)
        return self._items[id]

    def all(self) -> list[Student]:
        """Повернути новий список студентів у порядку додавання."""
        return list(self._items.values())

    def remove(self, id: int) -> None:
        """Видалити студента за id."""
        self._check_id(id)
        del self._items[id]
