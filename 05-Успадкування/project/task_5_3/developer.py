"""Розробник."""

from project.task_5_3.employee import Employee


class Developer(Employee):
    """Працівник з надбавкою за рівень."""

    LEVEL_ALLOWANCE: dict[str, float] = {
        "junior": 0.0,
        "middle": 5000.0,
        "senior": 12000.0,
    }

    def __init__(self, name: str, rate: float, level: str = "junior") -> None:
        """Викликати конструктор Employee та зберегти рівень."""
        super().__init__(name, rate)
        if not isinstance(level, str):
            raise TypeError("Рівень має бути рядком")
        if level not in self.LEVEL_ALLOWANCE:
            raise ValueError(f"Невідомий рівень: {level!r}")
        self.level: str = level

    def pay(self) -> float:
        """Додати надбавку за рівень до базової виплати."""
        return super().pay() + self.LEVEL_ALLOWANCE[self.level]
