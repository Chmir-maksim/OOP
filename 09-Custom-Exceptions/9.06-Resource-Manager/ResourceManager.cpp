from contextlib import contextmanager


class Resource:
    def __init__(self, name, log):
        self.name = name
        self.log = log

    def __enter__(self):
        self.log.append(f"Відкрито {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.log.append(f"Закрито {self.name}")
        return False


@contextmanager
def opened(name, log):
    log.append(f"Відкрито {name}")

    try:
        yield name
    finally:
        log.append(f"Закрито {name}")


log = []

try:
    with Resource("Файл 1", log):
        with opened("Файл 2", log):
            log.append("Робота з ресурсами")
            raise ValueError("Тестова помилка")

except ValueError:
    log.append("Помилку оброблено")

for item in log:
    print(item)
