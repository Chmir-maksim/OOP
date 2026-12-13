"""Ощадний рахунок."""

from project.task_5_5.account import Account, require_number


class SavingsAccount(Account):
    """Рахунок з відсотковою ставкою."""

    def __init__(self, balance: float = 0.0, interest_rate: float = 0.05) -> None:
        """Викликати конструктор Account та зберегти ставку (0.05 = 5 %)."""
        super().__init__(balance)
        interest_rate = require_number(interest_rate, "Відсоткова ставка")
        if interest_rate < 0:
            raise ValueError("Відсоткова ставка не може бути від'ємною")
        self.interest_rate: float = interest_rate

    def add_interest(self) -> float:
        """Нарахувати відсотки та повернути нараховану суму."""
        interest = round(self.balance * self.interest_rate, 2)
        if interest > 0:
            self.deposit(interest)
        return interest
