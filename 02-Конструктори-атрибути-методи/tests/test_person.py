import pytest

from project.person import Person


def test_from_full_name():
    p = Person.from_full_name("Іван Коваль")
    assert (p.first_name, p.last_name) == ("Іван", "Коваль")
    assert p.full_name() == "Іван Коваль"


def test_initials():
    assert Person("Іван", "Коваль").initials() == "І.К."
    assert Person("о", "ш").initials() == "О.Ш."


def test_invalid():
    with pytest.raises(ValueError):
        Person("", "Коваль")
    with pytest.raises(ValueError):
        Person.from_full_name("Іван")
    with pytest.raises(ValueError):
        Person.from_full_name("Іван Петрович Коваль")
    with pytest.raises(TypeError):
        Person.from_full_name(None)
