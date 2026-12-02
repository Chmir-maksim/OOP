from functools import singledispatch


@singledispatch
def describe(x):
    return f"Невідомий тип: {type(x).__name__}"


@describe.register
def _(x: int):
    return f"Ціле число: {x}"


@describe.register
def _(x: float):
    return f"Дійсне число: {x}"


@describe.register
def _(x: str):
    return f"Рядок: {x}"


@describe.register
def _(x: list):
    return f"Список із {len(x)} елементів"


@describe.register
def _(x: dict):
    return f"Словник із {len(x)} елементів"


class Calculator:
    def add(self, *args):
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in args):
            return sum(args)

        if all(isinstance(x, str) for x in args):
            return "".join(args)

        raise TypeError("Не можна змішувати числа та рядки")


print(describe(10))
print(describe(3.14))
print(describe("Привіт"))
print(describe([1, 2, 3]))
print(describe({"a": 1, "b": 2}))

calc = Calculator()

print(calc.add(5, 10, 15))
print(calc.add("Привіт ", "світ!"))
