"""Задача 2.6: квиток з унікальним id."""


class Ticket:
    """Квиток; кожен новий об'єкт отримує унікальний зростаючий id."""

    _created: int = 0  # атрибут класу — скільки квитків створено

    def __init__(self, owner: str = "") -> None:
        """Створює квиток і присвоює наступний id."""
        if not isinstance(owner, str):
            raise TypeError("owner має бути рядком")
        Ticket._created += 1
        self.id: int = Ticket._created
        self.owner: str = owner

    @classmethod
    def created(cls) -> int:
        """Кількість створених квитків."""
        return cls._created

    @classmethod
    def reset(cls) -> None:
        """Скидає лічильник (для тестів і демонстрації)."""
        cls._created = 0
