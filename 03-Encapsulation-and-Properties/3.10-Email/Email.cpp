class Email:
    def __init__(self, address):
        self.address = address

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, value):
        if value.count("@") != 1:
            raise ValueError("Адреса повинна містити одну @")

        user, domain = value.split("@")

        if not user or not domain:
            raise ValueError("Неправильна адреса")

        if "." not in domain:
            raise ValueError("Домен повинен містити крапку")

        self._address = value

    @property
    def user(self):
        return self._address.split("@")[0]

    @property
    def domain(self):
        return self._address.split("@")[1]


email = Email("maksym@gmail.com")

print(email.address)
print(email.user)
print(email.domain)
