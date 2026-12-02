from functools import total_ordering


@total_ordering
class Money:
    def __init__(self, cents, currency):
        self.cents = cents
        self.currency = currency

    def __add__(self, other):
        if other == 0:
            return self

        if self.currency != other.currency:
            raise ValueError("Різні валюти")

        return Money(self.cents + other.cents, self.currency)

    def __radd__(self, other):
        if other == 0:
            return self

        return self + other

    def __sub__(self, other):
        if self.currency != other.currency:
            raise ValueError("Різні валюти")

        return Money(self.cents - other.cents, self.currency)

    def __mul__(self, number):
        return Money(round(self.cents * number), self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return self.cents == other.cents and self.currency == other.currency

    def __lt__(self, other):
        if self.currency != other.currency:
            raise ValueError("Різні валюти")

        return self.cents < other.cents

    def __bool__(self):
        return self.cents != 0

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"


m1 = Money(10000, "UAH")
m2 = Money(5000, "UAH")

print(m1 + m2)
print(m1 - m2)
print(m1 * 2)
print(m1 > m2)

total = sum([m1, m2])
print(total)
