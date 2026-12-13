"""Незмінна грошова сума."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Money:
    """Невід'ємна сума у певній валюті. Зберігається як Decimal."""

    amount: Decimal
    currency: str = "UAH"

    def __post_init__(self) -> None:
        """Перевірити дані та перетворити суму на Decimal."""
        if isinstance(self.amount, bool) or not isinstance(
            self.amount, (int, float, Decimal)
        ):
            raise TypeError("Сума має бути числом")
        # Через str, щоб 0.1 не перетворилося на 0.1000000000000000055...
        amount = Decimal(str(self.amount))
        if not amount.is_finite() or amount < 0:
            raise ValueError("Сума має бути скінченною та невід'ємною")
        code = self.currency
        if not (
            isinstance(code, str)
            and len(code) == 3
            and code.isalpha()
            and code.isupper()
        ):
            raise ValueError("Валюта має бути кодом із трьох великих літер")
        # Звичайне присвоєння у frozen-класі заборонене.
        object.__setattr__(self, "amount", amount)

    def add(self, other: "Money") -> "Money":
        """Повернути новий об'єкт із сумою двох значень однієї валюти."""
        if not isinstance(other, Money):
            raise TypeError("Додавати можна лише Money")
        if other.currency != self.currency:
            raise ValueError("Різні валюти додавати не можна")
        return Money(self.amount + other.amount, self.currency)
