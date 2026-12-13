"""Коротка демонстрація роботи класів розділу 3."""
from project.bank_account import BankAccount
from project.circle import Circle
from project.email import Email
from project.temperature import Temperature


def main() -> None:
    """Запускає невелику демонстрацію."""
    acc = BankAccount("Олена", 100)
    acc.withdraw(30)
    print(acc.balance, acc.history())

    t = Temperature(100)
    print(t.fahrenheit)

    c = Circle(2)
    c.area
    c.area
    print(c.compute_count)  # 1

    e = Email("user@example.com")
    print(e.user, e.domain)


if __name__ == "__main__":
    main()
