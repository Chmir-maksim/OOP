import pytest

from project.rectangle import Rectangle


def test_area_perimeter():
    r = Rectangle(2, 3)
    assert r.area() == 6 and r.perimeter() == 10


def test_is_square():
    assert Rectangle(4, 4).is_square()
    assert not Rectangle(4, 5).is_square()


def test_invalid():
    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(ValueError):
        Rectangle(5, -1)
    with pytest.raises(TypeError):
        Rectangle("a", 1)
