import pytest

from project.registry import Registry


@pytest.fixture(autouse=True)
def clean():
    Registry.clear()
    yield
    Registry.clear()


def test_all_and_find():
    a, b = Registry("a"), Registry("b")
    assert Registry.all() == [a, b]
    assert Registry.find("b") is b


def test_find_missing_and_empty():
    assert Registry.all() == [] and Registry.find("x") is None
    Registry("a")
    assert Registry.find("x") is None


def test_clear_and_all_is_copy():
    Registry("a")
    Registry.all().clear()  # зміна копії не впливає на реєстр
    assert len(Registry.all()) == 1
    Registry.clear()
    assert Registry.all() == []


def test_invalid():
    with pytest.raises(ValueError):
        Registry("")
    with pytest.raises(TypeError):
        Registry.find(1)
    assert Registry.all() == []
