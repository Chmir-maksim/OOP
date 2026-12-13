import pytest

from project.fraction import Fraction


def test_reduction_and_sign():
    assert str(Fraction(2, 4)) == "1/2"
    f = Fraction(1, -2)
    assert (f.numerator, f.denominator) == (-1, 2)
    assert str(Fraction(4, 2)) == "2"


def test_arithmetic():
    a, b = Fraction(1, 2), Fraction(1, 3)
    assert a + b == Fraction(5, 6)
    assert a - b == Fraction(1, 6)
    assert a * b == Fraction(1, 6)
    assert a / b == Fraction(3, 2)
    assert a + 1 == 1 + a == Fraction(3, 2)
    assert a == Fraction(1, 2) and b == Fraction(1, 3)  # операнди цілі


def test_ordering_and_float():
    a, b = Fraction(1, 3), Fraction(1, 2)
    assert a < b and a <= b and b > a and b >= a
    assert sorted([b, a]) == [a, b]
    assert float(b) == 0.5
    assert hash(Fraction(2, 4)) == hash(Fraction(1, 2))


def test_invalid():
    with pytest.raises(ValueError):
        Fraction(1, 0)
    with pytest.raises(TypeError):
        Fraction(1.5, 2)
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 2) / Fraction(0, 5)


def test_incompatible_types():
    f = Fraction(1, 2)
    assert f.__add__("x") is NotImplemented
    assert f.__lt__("x") is NotImplemented
    assert f != "x"
    with pytest.raises(TypeError):
        f + 0.5
    assert repr(f) == "Fraction(1, 2)"
