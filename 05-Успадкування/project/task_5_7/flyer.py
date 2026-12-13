"""Той, хто вміє літати."""

from project.task_5_7.mover import Mover


class Flyer(Mover):
    """Той, хто вміє літати."""

    def __init__(self, name: str) -> None:
        """Передати ім'я далі по MRO через super()."""
        super().__init__(name)

    def move(self) -> list[str]:
        """Додати свій спосіб до результату наступного класу в MRO."""
        return ["літає", *super().move()]
