class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self._operations = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self._operations.append(f"Поповнення: +{amount}")

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            self._operations.append(f"Зняття: -{amount}")
        else:
            print("Недостатньо коштів!")

    def history(self):
        return self._operations.copy()


account = BankAccount("Максим", 1000)
account.deposit(500)
account.withdraw(200)

print(account.owner)
print(account.balance)
print(account.history())
