"""Банківський рахунок."""

import math

from project.task_9_1.errors import (
    AccountClosedError,
    InsufficientFundsError,
    InvalidAmountError,
)


class Account:
    """Рахунок із поповненням, зняттям коштів і закриттям."""

    def __init__(self, balance: float = 0) -> None:
        """Відкрити рахунок із невід'ємним початковим балансом."""
        if not (math.isfinite(balance) and balance >= 0):
            raise InvalidAmountError(balance)
        self._balance = balance
        self._closed = False

    @property
    def balance(self) -> float:
        """Поточний баланс."""
        return self._balance

    @property
    def is_closed(self) -> bool:
        """Чи закрито рахунок."""
        return self._closed

    def deposit(self, amount: float) -> None:
        """Поповнити рахунок на додатну суму."""
        self._check_open("deposit")
        self._check_amount(amount)
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """Зняти кошти, якщо їх достатньо."""
        self._check_open("withdraw")
        self._check_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def close(self) -> None:
        """Закрити рахунок. Повторне закриття є помилкою."""
        self._check_open("close")
        self._closed = True

    def _check_open(self, operation: str) -> None:
        """Переконатися, що рахунок відкритий."""
        if self._closed:
            raise AccountClosedError(operation)

    @staticmethod
    def _check_amount(amount: float) -> None:
        """Переконатися, що сума додатна та скінченна."""
        if not (math.isfinite(amount) and amount > 0):
            raise InvalidAmountError(amount)
