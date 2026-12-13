"""Легковий автомобіль."""

from project.task_5_2.vehicle import Vehicle


class Car(Vehicle):
    """Автомобіль на 4 колесах."""

    def __init__(self, brand: str, speed: float, seats: int = 5) -> None:
        """Викликати конструктор Vehicle та зберегти кількість місць."""
        super().__init__(brand, speed)
        if isinstance(seats, bool) or not isinstance(seats, int):
            raise TypeError("Кількість місць має бути цілим числом")
        if seats < 1:
            raise ValueError("Потрібне щонайменше одне місце")
        self.seats: int = seats

    def wheels(self) -> int:
        """Повернути 4."""
        return 4

    def describe(self) -> str:
        """Розширити базовий опис кількістю місць."""
        return f"Автомобіль {super().describe()}, місць: {self.seats}"
