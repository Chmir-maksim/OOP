"""Ієрархія банківських винятків."""


class BankError(Exception):
    """Базовий виняток для всіх банківських помилок."""


class InsufficientFundsError(BankError):
    """На рахунку недостатньо коштів."""

    def __init__(self, balance: float, needed: float) -> None:
        """Зберегти поточний баланс і потрібну суму."""
        super().__init__(f"Недостатньо коштів: баланс {balance}, потрібно {needed}")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Операція із закритим рахунком."""

    def __init__(self, operation: str) -> None:
        """Зберегти назву забороненої операції."""
        super().__init__(f"Рахунок закрито, операція '{operation}' неможлива")
        self.operation = operation


class InvalidAmountError(BankError, ValueError):
    """Сума не є додатним скінченним числом."""

    def __init__(self, amount: float) -> None:
        """Зберегти некоректну суму."""
        super().__init__(f"Сума має бути додатною, отримано {amount}")
        self.amount = amount
