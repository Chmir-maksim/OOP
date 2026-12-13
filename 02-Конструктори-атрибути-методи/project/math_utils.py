"""Задача 2.4: математичні утиліти (лише статичні методи)."""


def _int(value: int, name: str) -> int:
    """Перевіряє, що значення — ціле число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} має бути цілим числом")
    return value


class MathUtils:
    """Набір статичних математичних функцій. Об'єкти створювати не потрібно."""

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Найбільший спільний дільник (завжди невід'ємний)."""
        a, b = abs(_int(a, "a")), abs(_int(b, "b"))
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n: int) -> bool:
        """Чи є n простим числом."""
        if _int(n, "n") < 2:
            return False
        i = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += 1
        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Факторіал n (n >= 0)."""
        if _int(n, "n") < 0:
            raise ValueError("n не може бути від'ємним")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        """n-е число Фібоначчі (F0 = 0, F1 = 1)."""
        if _int(n, "n") < 0:
            raise ValueError("n не може бути від'ємним")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a
