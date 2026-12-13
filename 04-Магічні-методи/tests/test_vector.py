import pytest

from project.vector import Vector


def test_arithmetic_and_new_objects():
    a, b = Vector(1, 2), Vector(3, 4)
    assert a + b == Vector(4, 6)
    assert b - a == Vector(2, 2)
    assert a == Vector(1, 2) and b == Vector(3, 4)  # операнди не змінились


def test_scalar_mul_both_sides_neg_abs_dot():
    v = Vector(3, 4)
    assert v * 2 == 2 * v == Vector(6, 8)
    assert -v == Vector(-3, -4)
    assert abs(v) == 5
    assert v.dot(Vector(1, 2)) == 11


def test_zero_and_hash():
    assert Vector(0, 0) * 5 == Vector(0, 0)
    assert abs(Vector(0, 0)) == 0
    assert hash(Vector(1, 2)) == hash(Vector(1, 2))


def test_str_repr():
    assert str(Vector(1, 2)) == "(1, 2)"
    assert repr(Vector(1, 2)) == "Vector(1, 2)"


def test_invalid_data():
    with pytest.raises(TypeError):
        Vector("a", 1)
    with pytest.raises(ValueError):
        Vector(float("inf"), 0)


def test_incompatible_types():
    v = Vector(1, 1)
    assert v.__add__(5) is NotImplemented
    assert v.__mul__("x") is NotImplemented
    assert v.__eq__(5) is NotImplemented
    with pytest.raises(TypeError):
        v + 5
    with pytest.raises(TypeError):
        v.dot(5)
