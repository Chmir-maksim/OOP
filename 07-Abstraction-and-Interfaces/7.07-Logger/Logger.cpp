from abc import ABC, abstractmethod
import sys


class Logger(ABC):
    @abstractmethod
    def log(self, level, msg):
        pass


class ListLogger(Logger):
    def __init__(self):
        self.messages = []

    def log(self, level, msg):
        self.messages.append(f"[{level}] {msg}")


class StreamLogger(Logger):
    def __init__(self, stream=None):
        self.stream = stream if stream is not None else sys.stdout

    def log(self, level, msg):
        self.stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    def log(self, level, msg):
        pass


class OrderService:
    def __init__(self, logger):
        self.logger = logger

    def create_order(self, order_id, amount):
        if amount <= 0:
            self.logger.log(
                "ERROR",
                f"Замовлення {order_id} відхилено"
            )
            return False

        self.logger.log(
            "INFO",
            f"Замовлення {order_id} успішно створено на {amount} грн"
        )
        return True


logger = ListLogger()
service = OrderService(logger)

service.create_order(1, 1500)
service.create_order(2, -100)

for message in logger.messages:
    print(message)
