"""Компонент здоров'я."""


class Health:
    """Здоров'я (компонентний підхід: частина Entity, композиція)."""

    def __init__(self, max_hp: int) -> None:
        """Створити повне здоров'я."""
        if isinstance(max_hp, bool) or not isinstance(max_hp, int):
            raise TypeError("Здоров'я має бути цілим числом")
        if max_hp <= 0:
            raise ValueError("Здоров'я має бути додатним")
        self._hp = max_hp

    @property
    def hp(self) -> int:
        """Поточне здоров'я."""
        return self._hp

    def take_damage(self, amount: int) -> None:
        """Зменшити здоров'я, але не нижче нуля."""
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("Шкода має бути цілим числом")
        if amount < 0:
            raise ValueError("Шкода не може бути від'ємною")
        self._hp = max(0, self._hp - amount)
