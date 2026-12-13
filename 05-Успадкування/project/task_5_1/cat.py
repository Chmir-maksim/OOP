"""Кіт."""

from project.task_5_1.animal import Animal


class Cat(Animal):
    """Кіт, домашній або вуличний."""

    def __init__(self, name: str, indoor: bool = True) -> None:
        """Викликати конструктор Animal та зберегти, чи кіт домашній."""
        super().__init__(name)
        if not isinstance(indoor, bool):
            raise TypeError("indoor має бути булевим значенням")
        self.indoor: bool = indoor

    def speak(self) -> str:
        """Нявкнути."""
        return "Няв"

    def intro(self) -> str:
        """Розширити базове представлення місцем проживання."""
        place = "вдома" if self.indoor else "на вулиці"
        return f"{super().intro()} Я живу {place}."
