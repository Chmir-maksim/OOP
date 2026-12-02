class NotFoundError(Exception):
    pass


class UserNotFoundError(Exception):
    def __init__(self, user_id):
        self.user_id = user_id
        super().__init__(f"Користувача з ID {user_id} не знайдено")


class BatchError(Exception):
    def __init__(self, errors):
        self.errors = errors
        super().__init__(f"Під час обробки виникло помилок: {len(errors)}")


class Repository:
    def __init__(self, users):
        self.users = users

    def get(self, id):
        if id not in self.users:
            raise NotFoundError(f"ID {id} відсутній")

        return self.users[id]


class UserService:
    def __init__(self, repository):
        self.repository = repository

    def get_user(self, user_id):
        try:
            return self.repository.get(user_id)

        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    results = []
    errors = []

    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append((item, error))

    if errors:
        raise BatchError(errors)

    return results


repository = Repository({
    1: "Максим",
    2: "Олександр",
    3: "Андрій"
})

service = UserService(repository)

try:
    print(service.get_user(1))
    print(service.get_user(10))

except UserNotFoundError as error:
    print("Помилка:", error)
    print("Початкова причина:", error.__cause__)


try:
    result = process_all(
        [1, 2, 10, 3, 20],
        service.get_user
    )

    print(result)

except BatchError as error:
    print("\nПомилки пакетної обробки:")

    for item, problem in error.errors:
        print(f"ID {item}: {problem}")
