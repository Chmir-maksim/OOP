"""Собака."""

from project.task_5_1.animal import Animal


class Dog(Animal):
    """Собака з породою."""

    def __init__(self, name: str, breed: str = "дворняга") -> None:
        """Викликати конструктор Animal та зберегти породу."""
        super().__init__(name)
        if not isinstance(breed, str):
            raise TypeError("Порода має бути рядком")
        if not breed.strip():
            raise ValueError("Порода не може бути порожньою")
        self.breed: str = breed.strip()

    def speak(self) -> str:
        """Гавкнути."""
        return "Гав"

    def intro(self) -> str:
        """Розширити базове представлення породою."""
        return f"{super().intro()} Моя порода: {self.breed}."
