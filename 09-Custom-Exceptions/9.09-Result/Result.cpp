class Result:
    def __init__(self, value=None, error=None):
        self.value = value
        self.error = error

    @classmethod
    def ok(cls, value):
        return cls(value=value)

    @classmethod
    def err(cls, error):
        return cls(error=error)

    def is_ok(self):
        return self.error is None

    def map(self, fn):
        if not self.is_ok():
            return self

        try:
            return Result.ok(fn(self.value))
        except Exception as error:
            return Result.err(error)

    def unwrap(self):
        if not self.is_ok():
            raise self.error

        return self.value

    def unwrap_or(self, default):
        if self.is_ok():
            return self.value

        return default


def safe_div(a, b):
    if b == 0:
        return Result.err(ZeroDivisionError("Ділення на нуль"))

    return Result.ok(a / b)


def parse_int(s):
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as error:
        return Result.err(error)


result1 = safe_div(10, 2)
result2 = safe_div(10, 0)

print(result1.unwrap())
print(result2.unwrap_or(0))

result3 = parse_int("123")
result4 = parse_int("abc")

print(result3.unwrap())
print(result4.unwrap_or(-1))

# Використання map
result5 = parse_int("10").map(lambda x: x * 2)

print(result5.unwrap())
