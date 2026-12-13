"""Тести задачі 11.10 на фейках."""

import pytest

from project.task_11_10.abstractions import Notifier, PasswordHasher, UserRepository, Validator
from project.task_11_10.registration_service import RegistrationError, RegistrationService
from project.task_11_10.user import Pbkdf2Hasher, RegistrationRequest
from project.task_11_10.validators import EmailValidator, PasswordLengthValidator, UsernameValidator


class FakeRepository(UserRepository):
    """Користувачі в пам'яті."""

    def __init__(self) -> None:
        self.users = {}

    def exists(self, username):
        return username in self.users

    def add(self, user):
        self.users[user.username] = user


class FakeNotifier(Notifier):
    """Записує повідомлення."""

    def __init__(self) -> None:
        self.sent = []

    def send(self, recipient, message):
        self.sent.append((recipient, message))


class FakeHasher(PasswordHasher):
    """Передбачуваний хеш."""

    def hash(self, password):
        return f"hash-{len(password)}"


BASE_RULES = (UsernameValidator(), EmailValidator(), PasswordLengthValidator(8))


def make_service(rules=BASE_RULES):
    """Сервіс із фейками."""
    repository, notifier = FakeRepository(), FakeNotifier()
    service = RegistrationService(rules, repository, notifier, FakeHasher())
    return service, repository, notifier


def test_success():
    service, repository, notifier = make_service()
    user = service.register(RegistrationRequest("olia", "o@example.com", "12345678"))
    assert repository.users == {"olia": user}
    assert user.password_hash == "hash-8"
    assert notifier.sent == [("o@example.com", "Вітаємо, olia!")]


def test_all_errors_collected_and_nothing_saved():
    service, repository, notifier = make_service()
    with pytest.raises(RegistrationError) as error:
        service.register(RegistrationRequest("a", "bad", "1234567"))
    assert len(error.value.errors) == 3
    assert repository.users == {} and notifier.sent == []


def test_duplicate_username():
    service, _, notifier = make_service()
    request = RegistrationRequest("olia", "o@example.com", "12345678")
    service.register(request)
    with pytest.raises(RegistrationError):
        service.register(request)
    assert len(notifier.sent) == 1


def test_new_rule_without_changing_service():
    class CorporateEmail(Validator):
        def validate(self, request):
            return None if request.email.endswith("@firm.ua") else "Лише корпоративна пошта"

    service, _, _ = make_service((*BASE_RULES, CorporateEmail()))
    with pytest.raises(RegistrationError):
        service.register(RegistrationRequest("olia", "o@example.com", "12345678"))


def test_real_hasher_and_invalid_types():
    hasher = Pbkdf2Hasher()
    assert hasher.hash("secret-test") != hasher.hash("secret-test")
    with pytest.raises(TypeError):
        RegistrationRequest("olia", "o@example.com", None)
    with pytest.raises(ValueError):
        PasswordLengthValidator(0)
