class RetryError(Exception):
    def __init__(self, errors):
        self.errors = errors
        super().__init__(f"Не вдалося виконати функцію після {len(errors)} помилок")


def retry(fn, attempts, exceptions):
    if attempts <= 0:
        raise ValueError("Кількість спроб повинна бути більшою за 0")

    errors = []

    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)

    raise RetryError(errors)


counter = 0


def unstable_function():
    global counter
    counter += 1

    if counter < 3:
        raise ValueError("Тимчасова помилка")

    return "Успіх!"


try:
    result = retry(
        unstable_function,
        attempts=5,
        exceptions=(ValueError,)
    )
    print(result)

except RetryError as error:
    print("Всі спроби невдалі")

    for item in error.errors:
        print(item)
