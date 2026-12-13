"""Той, хто вміє ходити."""

from project.task_5_7.mover import Mover


class Walker(Mover):
    """Той, хто вміє ходити."""

    def __init__(self, name: str) -> None:
        """Передати ім'я далі по MRO через super()."""
        super().__init__(name)

    def move(self) -> list[str]:
        """Додати свій спосіб до результату наступного класу в MRO."""
        return ["ходить", *super().move()]
