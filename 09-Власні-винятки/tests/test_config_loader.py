"""Тести задачі 9.3."""

import pytest

from project.task_9_3.config_loader import load_port
from project.task_9_3.errors import ConfigError


@pytest.mark.parametrize("raw, port", [(8080, 8080), ("443", 443), (1, 1), (65535, 65535)])
def test_valid_port(raw: object, port: int) -> None:
    """Звичайні та граничні значення."""
    assert load_port({"port": raw}) == port


def test_missing_key_cause() -> None:
    """Відсутній ключ: причиною є KeyError."""
    with pytest.raises(ConfigError) as info:
        load_port({})
    assert info.value.key == "port"
    assert isinstance(info.value.__cause__, KeyError)


@pytest.mark.parametrize("raw, cause", [("abc", ValueError), ("", ValueError), (None, TypeError)])
def test_bad_value_cause(raw: object, cause: type[Exception]) -> None:
    """Нечислове значення зберігає первинну причину."""
    with pytest.raises(ConfigError) as info:
        load_port({"port": raw})
    assert info.value.value == raw
    assert isinstance(info.value.__cause__, cause)


@pytest.mark.parametrize("raw", [0, -5, 65536, 80.5, True])
def test_out_of_range_or_wrong_type(raw: object) -> None:
    """Порт поза діапазоном або не ціле число."""
    with pytest.raises(ConfigError) as info:
        load_port({"port": raw})
    assert info.value.value == raw
    assert info.value.__cause__ is None
