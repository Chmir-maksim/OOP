class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            print("Недостатньо коштів!")
            return False

        self.balance -= amount
        return True


class SavingsAccount(Account):
    def __init__(self, balance, interest_rate):
        super().__init__(balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest


class CheckingAccount(Account):
    def __init__(self, balance, overdraft_limit):
        super().__init__(balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            return False

        if amount > self.balance + self.overdraft_limit:
            print("Перевищено ліміт овердрафту!")
            return False

        self.balance -= amount
        return True


savings = SavingsAccount(10000, 5)
checking = CheckingAccount(5000, 2000)

savings.add_interest()
checking.withdraw(6000)

print("Накопичувальний рахунок:", savings.balance)
print("Поточний рахунок:", checking.balance)
