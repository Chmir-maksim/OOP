class ValidationError(Exception):
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_user(data):
    name = data.get("name")
    age = data.get("age")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("name", "Ім'я не може бути порожнім")

    if isinstance(age, bool) or not isinstance(age, int) or not 0 <= age <= 150:
        raise ValidationError("age", "Вік повинен бути від 0 до 150")

    if not isinstance(email, str) or "@" not in email:
        raise ValidationError("email", "Email повинен містити символ @")


def collect_errors(data):
    errors = []

    checks = [
        ("name", lambda: (
            isinstance(data.get("name"), str)
            and bool(data.get("name").strip())
        ), "Ім'я не може бути порожнім"),

        ("age", lambda: (
            isinstance(data.get("age"), int)
            and not isinstance(data.get("age"), bool)
            and 0 <= data.get("age") <= 150
        ), "Вік повинен бути від 0 до 150"),

        ("email", lambda: (
            isinstance(data.get("email"), str)
            and "@" in data.get("email")
        ), "Email повинен містити символ @")
    ]

    for field, check, message in checks:
        if not check():
            errors.append(ValidationError(field, message))

    return errors


user = {
    "name": "",
    "age": 200,
    "email": "example.com"
}

try:
    validate_user(user)
except ValidationError as error:
    print("Перша помилка:", error)

print("\nУсі помилки:")

for error in collect_errors(user):
    print(error)
