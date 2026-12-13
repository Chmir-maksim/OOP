"""Компонент атаки."""


class Attacker:
    """Атака (компонентний підхід: частина Entity, композиція)."""

    def __init__(self, damage: int) -> None:
        """Створити компонент із додатною силою удару."""
        if isinstance(damage, bool) or not isinstance(damage, int):
            raise TypeError("Шкода має бути цілим числом")
        if damage <= 0:
            raise ValueError("Шкода має бути додатною")
        self._damage = damage

    @property
    def damage(self) -> int:
        """Сила удару."""
        return self._damage
