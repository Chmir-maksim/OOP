"""Задача 3.1: банківський рахунок."""
from __future__ import annotations


class BankAccount:
    """Рахунок з власником і балансом (баланс лише для читання)."""

    def __init__(self, owner: str, initial_balance: float = 0) -> None:
        """Створює рахунок; власник непорожній, початковий баланс >= 0."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Власник не може бути порожнім")
        if initial_balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self._owner: str = owner.strip()
        self._balance: float = 0
        self._history: list[tuple[str, float]] = []
        if initial_balance > 0:
            self.deposit(initial_balance)

    @property
    def owner(self) -> str:
        """Ім'я власника (лише читання)."""
        return self._owner

    @property
    def balance(self) -> float:
        """Поточний баланс (лише читання)."""
        return self._balance

    def deposit(self, amount: float) -> None:
        """Поповнює рахунок; сума має бути додатною."""
        if amount <= 0:
            raise ValueError("Сума поповнення має бути додатною")
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount: float) -> None:
        """Знімає кошти; сума додатна, баланс не може піти нижче 0."""
        if amount <= 0:
            raise ValueError("Сума зняття має бути додатною")
        if amount > self._balance:
            raise ValueError("Недостатньо коштів")
        self._balance -= amount
        self._history.append(("withdraw", amount))

    def history(self) -> list[tuple[str, float]]:
        """Повертає копію списку операцій."""
        return list(self._history)
