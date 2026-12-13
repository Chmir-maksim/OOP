import pytest

from project.math_utils import MathUtils


def test_gcd():
    assert MathUtils.gcd(48, 18) == 6
    assert MathUtils.gcd(0, 5) == 5
    assert MathUtils.gcd(-12, 18) == 6


def test_is_prime():
    assert MathUtils.is_prime(2) and MathUtils.is_prime(97)
    assert not MathUtils.is_prime(1) and not MathUtils.is_prime(0)
    assert not MathUtils.is_prime(-7) and not MathUtils.is_prime(91)


def test_factorial_fibonacci():
    assert MathUtils.factorial(0) == 1 and MathUtils.factorial(5) == 120
    assert MathUtils.fibonacci(0) == 0 and MathUtils.fibonacci(1) == 1
    assert MathUtils.fibonacci(10) == 55


def test_invalid():
    with pytest.raises(ValueError):
        MathUtils.factorial(-1)
    with pytest.raises(ValueError):
        MathUtils.fibonacci(-1)
    with pytest.raises(TypeError):
        MathUtils.gcd(1.5, 2)
    with pytest.raises(TypeError):
        MathUtils.is_prime("7")
