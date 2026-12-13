"""Поточний рахунок з овердрафтом."""

from project.task_5_5.account import Account, require_number


class CheckingAccount(Account):
    """Рахунок, баланс якого може стати від'ємним у межах ліміту."""

    def __init__(self, balance: float = 0.0, overdraft_limit: float = 0.0) -> None:
        """Викликати конструктор Account та зберегти ліміт овердрафту."""
        super().__init__(balance)
        overdraft_limit = require_number(overdraft_limit, "Ліміт овердрафту")
        if overdraft_limit < 0:
            raise ValueError("Ліміт овердрафту не може бути від'ємним")
        self.overdraft_limit: float = round(overdraft_limit, 2)

    def available_funds(self) -> float:
        """Додати ліміт овердрафту до базової доступної суми."""
        return round(super().available_funds() + self.overdraft_limit, 2)

    def withdraw(self, amount: float) -> None:
        """Зняти кошти, пояснивши відмову через перевищення овердрафту."""
        if self._check_amount(amount) > self.available_funds():
            raise ValueError("Перевищено ліміт овердрафту")
        super().withdraw(amount)
