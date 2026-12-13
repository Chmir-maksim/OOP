"""Задача 2.10: реєстр екземплярів."""
from typing import Optional


class Registry:
    """Клас, що веде список усіх створених екземплярів на рівні класу."""

    _instances: list["Registry"] = []

    def __init__(self, name: str) -> None:
        """Створює екземпляр з ім'ям і реєструє його."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name не може бути порожнім")
        self.name: str = name
        Registry._instances.append(self)

    @classmethod
    def all(cls) -> list["Registry"]:
        """Копія списку всіх екземплярів."""
        return list(cls._instances)

    @classmethod
    def find(cls, name: str) -> Optional["Registry"]:
        """Перший екземпляр із заданим ім'ям або None."""
        if not isinstance(name, str):
            raise TypeError("name має бути рядком")
        return next((i for i in cls._instances if i.name == name), None)

    @classmethod
    def clear(cls) -> None:
        """Очищає реєстр."""
        cls._instances.clear()
