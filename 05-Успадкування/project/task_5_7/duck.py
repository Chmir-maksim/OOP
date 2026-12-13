"""Качка з множинним успадкуванням."""

from project.task_5_7.flyer import Flyer
from project.task_5_7.swimmer import Swimmer
from project.task_5_7.walker import Walker


class Duck(Flyer, Swimmer, Walker):
    """Качка літає, плаває та ходить."""

    def __init__(self, name: str) -> None:
        """Запустити ланцюжок конструкторів за MRO."""
        super().__init__(name)

    def move(self) -> list[str]:
        """Зібрати всі способи пересування та записати їх у журнал."""
        ways = super().move()
        self.history.extend(ways)
        return ways

    @classmethod
    def mro_names(cls) -> list[str]:
        """Повернути назви класів у порядку MRO."""
        return [klass.__name__ for klass in cls.__mro__]
