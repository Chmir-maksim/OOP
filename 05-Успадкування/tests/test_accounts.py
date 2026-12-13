"""Тести задачі 5.5."""

import pytest

from project.task_5_5.account import Account
from project.task_5_5.checking_account import CheckingAccount
from project.task_5_5.savings_account import SavingsAccount


def test_interest() -> None:
    """add_interest() збільшує баланс."""
    account = SavingsAccount(1000, 0.05)
    assert isinstance(account, Account)
    assert account.add_interest() == 50
    assert account.balance == 1050


def test_overdraft_boundary() -> None:
    """Можна зняти рівно баланс плюс ліміт, але не на копійку більше."""
    account = CheckingAccount(100, 50)
    assert isinstance(account, Account)
    with pytest.raises(ValueError):
        account.withdraw(150.01)
    account.withdraw(150)
    assert account.balance == -50


def test_base_withdraw_and_zero() -> None:
    """Звичайний рахунок не йде в мінус; відсотки з нуля нульові."""
    account = Account(10)
    account.withdraw(10)
    assert account.balance == 0
    with pytest.raises(ValueError):
        account.withdraw(0.01)
    assert SavingsAccount(0).add_interest() == 0


@pytest.mark.parametrize("amount", [0, -5, 0.001, float("nan")])
def test_invalid_amount(amount: float) -> None:
    """Некоректна сума не змінює баланс."""
    account = CheckingAccount(100, 10)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.balance == 100


def test_invalid_constructor() -> None:
    """Некоректні параметри відхиляються."""
    with pytest.raises(ValueError):
        Account(-1)
    with pytest.raises(ValueError):
        SavingsAccount(10, -0.1)
    with pytest.raises(TypeError):
        CheckingAccount(10, "5")  # type: ignore[arg-type]
