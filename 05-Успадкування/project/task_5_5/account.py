"""Базовий банківський рахунок."""


def require_number(value: float, label: str) -> float:
    """Перевірити, що value є скінченним числом."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label}: очікується число")
    if not float("-inf") < value < float("inf"):
        raise ValueError(f"{label}: значення має бути скінченним")
    return float(value)


class Account:
    """Рахунок з балансом, точність до копійок."""

    def __init__(self, balance: float = 0.0) -> None:
        """Відкрити рахунок з невід'ємним балансом."""
        balance = require_number(balance, "Баланс")
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self._balance: float = round(balance, 2)

    @property
    def balance(self) -> float:
        """Поточний баланс."""
        return self._balance

    @staticmethod
    def _check_amount(amount: float) -> float:
        """Перевірити, що сума операції не менша за копійку."""
        amount = round(require_number(amount, "Сума"), 2)
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        return amount

    def available_funds(self) -> float:
        """Повернути суму, доступну для зняття."""
        return self.balance

    def deposit(self, amount: float) -> None:
        """Поповнити рахунок."""
        self._balance = round(self._balance + self._check_amount(amount), 2)

    def withdraw(self, amount: float) -> None:
        """Зняти кошти в межах доступної суми."""
        amount = self._check_amount(amount)
        if amount > self.available_funds():
            raise ValueError("Недостатньо коштів")
        self._balance = round(self._balance - amount, 2)
