"""Тести задачі 9.5."""

import pytest

from project.task_9_5.database import Database
from project.task_9_5.transaction import Transaction


def test_commit() -> None:
    """Без помилок зміни зберігаються."""
    db = Database({"a": 1})
    with Transaction(db):
        db.data["b"] = 2
    assert db.data == {"a": 1, "b": 2}


def test_rollback_and_reraise() -> None:
    """Зміни відкочуються, той самий виняток летить далі."""
    db = Database({"a": 1, "tags": ["x"]})
    data = db.data
    failure = RuntimeError("збій")
    with pytest.raises(RuntimeError) as info:
        with Transaction(db):
            db.data["a"] = 100
            db.data["new"] = True
            db.data["tags"].append("y")
            raise failure
    assert info.value is failure
    assert db.data == {"a": 1, "tags": ["x"]}
    assert db.data is data


def test_empty_database() -> None:
    """Граничний випадок: порожня база лишається порожньою."""
    db = Database()
    with pytest.raises(KeyError):
        with Transaction(db):
            db.data["a"] = 1
            db.data["missing"]
    assert db.data == {}


def test_nested_transactions() -> None:
    """Внутрішній відкат не скасовує зміни зовнішньої транзакції."""
    db = Database()
    transaction = Transaction(db)
    with transaction:
        db.data["outer"] = 1
        with pytest.raises(ValueError):
            with transaction:
                db.data["inner"] = 2
                raise ValueError
    assert db.data == {"outer": 1}
