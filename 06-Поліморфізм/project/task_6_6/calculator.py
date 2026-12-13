"""Калькулятор з поліморфним додаванням."""

from numbers import Number


class Calculator:
    """Додає числа або склеює рядки."""

    def add(self, *args: Number | str) -> Number | str:
        """Скласти числа чи склеїти рядки; змішувати їх не можна."""
        if not args:
            raise ValueError("Потрібен хоча б один аргумент")
        if all(isinstance(arg, str) for arg in args):
            return "".join(args)
        if all(isinstance(arg, Number) and not isinstance(arg, bool) for arg in args):
            return sum(args[1:], args[0])
        raise TypeError("Аргументи мають бути всі числами або всі рядками")
