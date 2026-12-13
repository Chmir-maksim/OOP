"""Демонстрація задач 9.1-9.10. Запуск: python -m project.main."""

import sys

from project.task_9_1.account import Account
from project.task_9_1.errors import BankError
from project.task_9_2.validation import collect_errors
from project.task_9_3.config_loader import load_port
from project.task_9_3.errors import ConfigError
from project.task_9_4.errors import RetryError
from project.task_9_4.retry import retry
from project.task_9_5.database import Database
from project.task_9_5.transaction import Transaction
from project.task_9_6.opened import opened
from project.task_9_6.resource import Resource
from project.task_9_7.errors import ContractError
from project.task_9_7.isqrt import isqrt
from project.task_9_7.stack import Stack
from project.task_9_8.errors import InvariantError
from project.task_9_8.interval import Interval
from project.task_9_9.operations import parse_int, safe_div
from project.task_9_10.batch import process_all
from project.task_9_10.errors import BatchError
from project.task_9_10.repository import Repository
from project.task_9_10.user_service import UserService


def main() -> None:
    """Показати роботу всіх задач."""
    sys.stdout.reconfigure(encoding="utf-8")

    print("=== 9.1 Банківський рахунок ===")
    account = Account(100)
    try:
        account.withdraw(500)
    except BankError as error:
        print(type(error).__name__, "-", error)
    account.close()
    try:
        account.deposit(10)
    except BankError as error:
        print(type(error).__name__, "-", error)

    print("\n=== 9.2 Перевірка користувача ===")
    for problem in collect_errors({"name": "", "age": 200, "email": "немає"}):
        print(problem)

    print("\n=== 9.3 Конфігурація ===")
    try:
        load_port({"port": "abc"})
    except ConfigError as error:
        print(error, "| причина:", type(error.__cause__).__name__)

    print("\n=== 9.4 Повторні спроби ===")
    try:
        retry(lambda: int("x"), 3, (ValueError,))
    except RetryError as error:
        print(error)

    print("\n=== 9.5 Транзакція ===")
    db = Database({"a": 1})
    try:
        with Transaction(db):
            db.data["a"] = 2
            raise RuntimeError("збій")
    except RuntimeError:
        print("Після відкату:", db.data)

    print("\n=== 9.6 Ресурси ===")
    log: list[str] = []
    with Resource("зовнішній", log):
        with opened("внутрішній", log):
            pass
    print(log)

    print("\n=== 9.7 Контракти ===")
    print("isqrt(17) =", isqrt(17))
    for action in (lambda: isqrt(-1), Stack().pop):
        try:
            action()
        except ContractError as error:
            print(error)

    print("\n=== 9.8 Інтервал ===")
    interval = Interval(1, 5)
    try:
        interval.set_lo(10)
    except InvariantError as error:
        print(error)
    print("Стан не змінився:", interval.lo, interval.hi)

    print("\n=== 9.9 Result ===")
    print(safe_div(10, 4).unwrap())
    print(parse_int("abc").unwrap_or(0))

    print("\n=== 9.10 Шари та пакетна обробка ===")
    service = UserService(Repository({1: "Олена"}))
    try:
        process_all([1, 2, 3], service.get_user)
    except BatchError as error:
        print(error)
        for problem in error.errors:
            print(" -", problem, "| причина:", type(problem.__cause__).__name__)


if __name__ == "__main__":
    main()
