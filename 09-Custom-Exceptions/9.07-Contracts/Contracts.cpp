from functools import wraps


class ContractError(Exception):
    pass


def requires(pred, msg):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError(msg)

            return func(*args, **kwargs)

        return wrapper
    return decorator


def ensures(pred, msg):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            if not pred(result):
                raise ContractError(msg)

            return result

        return wrapper
    return decorator


@requires(lambda n: isinstance(n, int) and not isinstance(n, bool) and n >= 0,
          "Число повинно бути невід'ємним цілим")
@ensures(lambda r: r * r <= n < (r + 1) ** 2,
         "Результат не відповідає умові")
def isqrt(n):
    return int(n ** 0.5)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    @requires(lambda self: len(self.items) > 0, "Стек порожній")
    def pop(self):
        return self.items.pop()


print("Корінь:", isqrt(25))
print("Корінь:", isqrt(30))

stack = Stack()
stack.push(10)
stack.push(20)

print("Видалено:", stack.pop())

try:
    stack.pop()
    stack.pop()
except ContractError as error:
    print("Помилка:", error)
