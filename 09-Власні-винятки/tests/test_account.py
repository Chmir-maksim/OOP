"""Тести задачі 9.1."""

import pytest

from project.task_9_1.account import Account
from project.task_9_1.errors import (
    AccountClosedError,
    BankError,
    InsufficientFundsError,
    InvalidAmountError,
)


def test_deposit_and_withdraw() -> None:
    """Звичайний випадок."""
    account = Account(100)
    account.deposit(50)
    account.withdraw(30)
    assert account.balance == 120


def test_withdraw_whole_balance() -> None:
    """Граничний випадок: можна зняти все до нуля."""
    account = Account(100)
    account.withdraw(100)
    assert account.balance == 0


def test_insufficient_funds_attributes() -> None:
    """Виняток несе баланс і потрібну суму, стан не змінюється."""
    account = Account(100)
    with pytest.raises(InsufficientFundsError) as info:
        account.withdraw(101)
    assert (info.value.balance, info.value.needed) == (100, 101)
    assert account.balance == 100


@pytest.mark.parametrize("operation", ["deposit", "withdraw", "close"])
def test_closed_account(operation: str) -> None:
    """Закритий рахунок відхиляє всі операції."""
    account = Account(10)
    account.close()
    args = () if operation == "close" else (5,)
    with pytest.raises(AccountClosedError) as info:
        getattr(account, operation)(*args)
    assert info.value.operation == operation


@pytest.mark.parametrize("amount", [0, -1, float("nan"), float("inf")])
def test_invalid_amount(amount: float) -> None:
    """Некоректна сума не змінює баланс."""
    account = Account(10)
    with pytest.raises(InvalidAmountError):
        account.deposit(amount)
    assert account.balance == 10


def test_bank_error_catches_all() -> None:
    """except BankError ловить усі банківські винятки."""
    closed = Account()
    closed.close()
    actions = [
        lambda: Account().withdraw(1),
        lambda: closed.deposit(1),
        lambda: Account().deposit(-1),
    ]
    caught = []
    for action in actions:
        try:
            action()
        except BankError as error:
            caught.append(type(error))
    assert caught == [InsufficientFundsError, AccountClosedError, InvalidAmountError]
