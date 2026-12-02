from math import gcd
from functools import total_ordering


@total_ordering
class Fraction:
    def __init__(self, numerator, denominator=1):
        if denominator == 0:
            raise ValueError("Знаменник не може бути 0")

        common = gcd(numerator, denominator)

        self.numerator = numerator // common
        self.denominator = denominator // common

        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1

    def __add__(self, other):
        return Fraction(
            self.numerator * other.denominator +
            other.numerator * self.denominator,
            self.denominator * other.denominator
        )

    def __sub__(self, other):
        return Fraction(
            self.numerator * other.denominator -
            other.numerator * self.denominator,
            self.denominator * other.denominator
        )

    def __mul__(self, other):
        return Fraction(
            self.numerator * other.numerator,
            self.denominator * other.denominator
        )

    def __truediv__(self, other):
        if other.numerator == 0:
            raise ZeroDivisionError("Ділення на нуль")

        return Fraction(
            self.numerator * other.denominator,
            self.denominator * other.numerator
        )

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator == other.numerator and
                self.denominator == other.denominator)

    def __lt__(self, other):
        return (self.numerator * other.denominator <
                other.numerator * self.denominator)

    def __float__(self):
        return self.numerator / self.denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"


f1 = Fraction(1, 2)
f2 = Fraction(1, 3)

print(f1 + f2)
print(f1 - f2)
print(f1 * f2)
print(f1 / f2)
print(float(f1))
print(f1 < f2)
