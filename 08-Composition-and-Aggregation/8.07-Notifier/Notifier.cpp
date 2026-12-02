from abc import ABC, abstractmethod


class Transport(ABC):
    @abstractmethod
    def send(self, to, message):
        pass


class SmtpTransport(Transport):
    def send(self, to, message):
        print(f"Email відправлено на {to}: {message}")


class FakeTransport(Transport):
    def __init__(self):
        self.messages = []

    def send(self, to, message):
        self.messages.append({
            "to": to,
            "message": message
        })


class Notifier:
    def __init__(self, transport):
        self.transport = transport

    def notify(self, to, message):
        self.transport.send(to, message)


fake = FakeTransport()
notifier = Notifier(fake)

notifier.notify("test@gmail.com", "Привіт! Це тест.")

print("Збережені повідомлення:")
print(fake.messages)

assert len(fake.messages) == 1
assert fake.messages[0]["to"] == "test@gmail.com"

print("Тест успішно пройдено!")
