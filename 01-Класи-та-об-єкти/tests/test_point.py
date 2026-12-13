import pytest

from project.point import Point


def test_distance_and_move():
    a, b = Point(0, 0), Point(3, 4)
    assert a.distance_to(b) == 5
    a.move(3, 4)
    assert (a.x, a.y) == (3, 4) and a.distance_to(b) == 0


def test_is_origin_and_independence():
    a, b = Point(), Point(1, 0)
    assert a.is_origin() and not b.is_origin()
    b.move(-1, 0)
    assert b.is_origin() and a.is_origin()


def test_invalid():
    with pytest.raises(TypeError):
        Point("1", 2)
    with pytest.raises(ValueError):
        Point(float("inf"), 0)
    with pytest.raises(TypeError):
        Point().distance_to((1, 2))
