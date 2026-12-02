class BankError(Exception):
    pass


class InsufficientFundsError(BankError):
    def __init__(self, balance, needed):
        self.balance = balance
        self.needed = needed
        super().__init__(
            f"Недостатньо коштів. Баланс: {balance}, потрібно: {needed}"
        )


class AccountClosedError(BankError):
    pass


class Account:
    def __init__(self, balance=0):
        self.balance = balance
        self.closed = False

    def deposit(self, amount):
        if self.closed:
            raise AccountClosedError("Рахунок закритий")

        if amount <= 0:
            raise ValueError("Сума повинна бути більшою за 0")

        self.balance += amount

    def withdraw(self, amount):
        if self.closed:
            raise AccountClosedError("Рахунок закритий")

        if amount <= 0:
            raise ValueError("Сума повинна бути більшою за 0")

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

    def close(self):
        if self.closed:
            raise AccountClosedError("Рахунок вже закритий")

        self.closed = True


account = Account(1000)

try:
    account.withdraw(1500)
except BankError as error:
    print("Банківська помилка:", error)

account.close()

try:
    account.deposit(500)
except BankError as error:
    print("Банківська помилка:", error)
