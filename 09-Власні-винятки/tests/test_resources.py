"""Тести задачі 9.6."""

from contextlib import AbstractContextManager
from collections.abc import Callable

import pytest

from project.task_9_6.opened import opened
from project.task_9_6.resource import Resource

Factory = Callable[[str, list[str]], AbstractContextManager[object]]
FACTORIES: list[Factory] = [Resource, opened]


@pytest.mark.parametrize("factory", FACTORIES)
def test_open_and_close(factory: Factory) -> None:
    """Звичайне відкриття та закриття."""
    log: list[str] = []
    with factory("a", log):
        assert log == ["open a"]
    assert log == ["open a", "close a"]


@pytest.mark.parametrize("factory", FACTORIES)
def test_nested_close_order(factory: Factory) -> None:
    """Вкладені ресурси закриваються у зворотному порядку."""
    log: list[str] = []
    with factory("a", log), factory("b", log):
        pass
    assert log == ["open a", "open b", "close b", "close a"]


@pytest.mark.parametrize("factory", FACTORIES)
def test_close_on_error(factory: Factory) -> None:
    """При помилці всі ресурси закриті, виняток не погашено."""
    log: list[str] = []
    with pytest.raises(ZeroDivisionError):
        with factory("a", log):
            with factory("b", log):
                1 / 0
    assert log == ["open a", "open b", "close b", "close a"]


def test_mixed_resources() -> None:
    """Клас і функція коректно вкладаються один в одного."""
    log: list[str] = []
    with Resource("клас", log) as resource, opened("функція", log) as name:
        assert (resource.name, name) == ("клас", "функція")
    assert log == ["open клас", "open функція", "close функція", "close клас"]
