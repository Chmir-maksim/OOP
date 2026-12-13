"""Сервіс реєстрації."""

from collections.abc import Iterable

from project.task_11_10.abstractions import Notifier, PasswordHasher, UserRepository, Validator
from project.task_11_10.user import RegistrationRequest, User
from project.validation import require_instance


class RegistrationError(ValueError):
    """Реєстрацію відхилено; errors містить усі причини."""

    def __init__(self, errors: list[str]) -> None:
        """Зберігає список помилок."""
        super().__init__("; ".join(errors))
        self.errors = errors


class RegistrationService:
    """Оркеструє перевірку, збереження та сповіщення."""

    def __init__(
        self,
        validators: Iterable[Validator],
        repository: UserRepository,
        notifier: Notifier,
        hasher: PasswordHasher,
    ) -> None:
        """Отримує лише абстракції."""
        self._validators = tuple(require_instance(v, Validator, "validator") for v in validators)
        self._repository = require_instance(repository, UserRepository, "repository")
        self._notifier = require_instance(notifier, Notifier, "notifier")
        self._hasher = require_instance(hasher, PasswordHasher, "hasher")

    def register(self, request: RegistrationRequest) -> User:
        """Реєструє користувача або кидає RegistrationError."""
        require_instance(request, RegistrationRequest, "request")
        errors = [e for v in self._validators if (e := v.validate(request)) is not None]
        if self._repository.exists(request.username):
            errors.append("Ім'я користувача вже зайняте")
        if errors:
            raise RegistrationError(errors)
        user = User(request.username, request.email, self._hasher.hash(request.password))
        self._repository.add(user)
        self._notifier.send(user.email, f"Вітаємо, {user.username}!")
        return user
