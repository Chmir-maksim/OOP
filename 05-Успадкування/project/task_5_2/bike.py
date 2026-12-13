"""Велосипед."""

from project.task_5_2.vehicle import Vehicle


class Bike(Vehicle):
    """Двоколісний транспорт."""

    def __init__(self, brand: str, speed: float, has_bell: bool = True) -> None:
        """Викликати конструктор Vehicle та зберегти наявність дзвінка."""
        super().__init__(brand, speed)
        if not isinstance(has_bell, bool):
            raise TypeError("has_bell має бути булевим значенням")
        self.has_bell: bool = has_bell

    def wheels(self) -> int:
        """Повернути 2."""
        return 2

    def describe(self) -> str:
        """Розширити базовий опис інформацією про дзвінок."""
        bell = "є" if self.has_bell else "немає"
        return f"Велосипед {super().describe()}, дзвінок: {bell}"
