"""Корова."""

from project.task_5_1.animal import Animal


class Cow(Animal):
    """Корова з добовим надоєм."""

    def __init__(self, name: str, milk_per_day: float = 0.0) -> None:
        """Викликати конструктор Animal та зберегти надій у літрах."""
        super().__init__(name)
        if isinstance(milk_per_day, bool) or not isinstance(milk_per_day, (int, float)):
            raise TypeError("Надій має бути числом")
        if not 0 <= milk_per_day < float("inf"):
            raise ValueError("Надій має бути скінченним і невід'ємним")
        self.milk_per_day: float = float(milk_per_day)

    def speak(self) -> str:
        """Помукати."""
        return "Му"
