"""Тести задачі 7.9."""

import pytest

from project.task_7_9.exclaim_plugin import ExclaimPlugin
from project.task_7_9.plugin import Plugin
from project.task_7_9.plugin_manager import PluginManager
from project.task_7_9.upper_plugin import UpperPlugin


def test_run_all_in_order() -> None:
    """Плагіни застосовуються по черзі."""
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)
    assert manager.names == ["upper", "exclaim"]
    assert manager.run_all("hi") == "HI!"


def test_empty_and_independent() -> None:
    """Без плагінів дані не змінюються; менеджери незалежні."""
    first, second = PluginManager(), PluginManager()
    first.register(ExclaimPlugin)
    assert second.run_all("hi") == "hi"
    assert first.run_all("") == "!"


@pytest.mark.parametrize("bad", [str, object(), UpperPlugin(), Plugin])
def test_register_invalid(bad: object) -> None:
    """Не підклас, екземпляр або сам Plugin — TypeError."""
    with pytest.raises(TypeError):
        PluginManager().register(bad)


def test_duplicate_bad_data_and_abstract() -> None:
    """Дублікат, нерядкові дані та пряме створення Plugin."""
    manager = PluginManager()
    manager.register(UpperPlugin)
    with pytest.raises(ValueError):
        manager.register(UpperPlugin)
    with pytest.raises(TypeError):
        manager.run_all(5)
    with pytest.raises(TypeError):
        Plugin()
