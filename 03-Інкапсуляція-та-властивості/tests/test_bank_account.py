"""Тести для BankAccount."""
import pytest

from project.bank_account import BankAccount


def test_deposit_and_withdraw():
    """Звичайний випадок: поповнення та зняття."""
    acc = BankAccount("Іван", 100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120
    assert acc.owner == "Іван"


def test_withdraw_all_boundary():
    """Межа: зняття всього балансу дає 0."""
    acc = BankAccount("Іван", 10)
    acc.withdraw(10)
    assert acc.balance == 0


def test_invalid_operations():
    """Некоректні дані викликають ValueError."""
    acc = BankAccount("Іван", 10)
    with pytest.raises(ValueError):
        acc.withdraw(11)
    with pytest.raises(ValueError):
        acc.deposit(0)
    with pytest.raises(ValueError):
        BankAccount("  ")


def test_balance_read_only():
    """Баланс не можна змінити напряму."""
    acc = BankAccount("Іван")
    with pytest.raises(AttributeError):
        acc.balance = 5


def test_history_is_copy():
    """history() повертає копію."""
    acc = BankAccount("Іван")
    acc.deposit(5)
    h = acc.history()
    h.append(("hack", 1))
    assert acc.history() == [("deposit", 5)]
