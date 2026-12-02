class Notifier:
    def send(self, to, text):
        raise NotImplementedError


class EmailNotifier(Notifier):
    def send(self, to, text):
        return f"Email для {to}: {text}"


class SmsNotifier(Notifier):
    def send(self, to, text):
        short_text = text[:20]
        return f"SMS для {to}: {short_text}"


class PushNotifier(Notifier):
    def send(self, to, text):
        return f"Push для {to}: {text}"


def broadcast(notifiers, to, text):
    messages = []

    for notifier in notifiers:
        messages.append(notifier.send(to, text))

    return messages


notifiers = [
    EmailNotifier(),
    SmsNotifier(),
    PushNotifier()
]

result = broadcast(notifiers, "Максим", "Привіт! Це тестове повідомлення.")

for message in result:
    print(message)
