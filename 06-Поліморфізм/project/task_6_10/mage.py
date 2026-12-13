"""Маг."""

from project.task_6_10.character import Character, check_int


class Mage(Character):
    """Маг витрачає ману; без мани б'є слабо."""

    def __init__(
        self,
        name: str,
        damage: int = 30,
        mana: int = 30,
        cost: int = 10,
        weak_damage: int = 2,
    ) -> None:
        """Створити мага із запасом мани."""
        super().__init__(name, damage)
        self.mana: int = check_int(mana, "Мана", 0)
        self.cost: int = check_int(cost, "Вартість чар", 1)
        self.weak_damage: int = check_int(weak_damage, "Слабкий удар", 1)

    def attack(self) -> int:
        """Чари, якщо вистачає мани, інакше слабкий удар."""
        if self.mana < self.cost:
            return self.weak_damage
        self.mana -= self.cost
        return self.damage
