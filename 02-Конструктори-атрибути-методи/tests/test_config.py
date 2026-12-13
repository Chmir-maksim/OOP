import pytest

from project.config import Config


def test_get_instance_then_default():
    c = Config({"theme": "dark"})
    assert c.get("theme") == "dark"
    assert c.get("language") == Config.defaults["language"]


def test_isolation_between_objects():
    a, b = Config(), Config()
    a.set("theme", "dark")
    assert a.get("theme") == "dark"
    assert b.get("theme") == "light"
    assert Config.defaults["theme"] == "light"


def test_input_dict_is_copied():
    src = {"theme": "dark"}
    c = Config(src)
    src["theme"] = "x"
    assert c.get("theme") == "dark"


def test_invalid():
    with pytest.raises(KeyError):
        Config().get("unknown")
    with pytest.raises(TypeError):
        Config([1, 2])
    with pytest.raises(ValueError):
        Config().set("", 1)
