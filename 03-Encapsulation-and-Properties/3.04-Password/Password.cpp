import hashlib


class Password:
    def __init__(self):
        self._hash = None

    def set(self, new):
        if len(new) < 8:
            raise ValueError("Пароль повинен містити мінімум 8 символів")

        self._hash = hashlib.sha256(new.encode()).hexdigest()

    def check(self, candidate):
        if self._hash is None:
            return False

        candidate_hash = hashlib.sha256(candidate.encode()).hexdigest()
        return self._hash == candidate_hash


password = Password()

password.set("Python123")

print(password.check("Python123"))
print(password.check("12345678"))
