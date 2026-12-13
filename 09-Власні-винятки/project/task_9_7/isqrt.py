"""Цілочисельний квадратний корінь із контрактами."""

from project.task_9_7.contracts import ensures, requires


@requires(lambda n: isinstance(n, int) and n >= 0, "n має бути цілим і n >= 0")
@ensures(lambda r, n: r * r <= n < (r + 1) ** 2, "порушено r² <= n < (r+1)²")
def isqrt(n: int) -> int:
    """Повернути цілу частину квадратного кореня з n (метод Ньютона)."""
    if n < 2:
        return n
    current = n
    following = (current + n // current) // 2
    while following < current:
        current = following
        following = (current + n // current) // 2
    return current
