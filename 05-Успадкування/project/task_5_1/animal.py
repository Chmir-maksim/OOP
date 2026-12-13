"""Базовий клас тварини."""

from abc import ABC, abstractmethod


class Animal(ABC):
    """Тварина з ім'ям; голос визначають нащадки."""

    def __init__(self, name: str) -> None:
        """Зберегти непорожнє ім'я."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name: str = name.strip()

    @abstractmethod
    def speak(self) -> str:
        """Повернути звук тварини."""

    def intro(self) -> str:
        """Представитися, використовуючи speak() нащадка."""
        return f"Я {self.name}. {self.speak()}!"
