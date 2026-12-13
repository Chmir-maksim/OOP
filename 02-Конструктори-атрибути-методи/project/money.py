"""Задача 2.7: гроші в копійках."""
import math
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class Money:
    """Сума грошей, що зберігається в копійках (ціле невід'ємне число)."""

    def __init__(self, kopecks: int = 0) -> None:
        """Створює суму з кількості копійок."""
        if isinstance(kopecks, bool) or not isinstance(kopecks, int):
            raise TypeError("kopecks має бути цілим числом")
        if kopecks < 0:
            raise ValueError("сума не може бути від'ємною")
        self.kopecks: int = kopecks

    @classmethod
    def from_float(cls, x: float) -> "Money":
        """Створює суму з гривень (число), з округленням до копійки."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("x має бути числом")
        if not math.isfinite(x):
            raise ValueError("x має бути скінченним")
        return cls(int((Decimal(str(x)) * 100).quantize(Decimal(1), ROUND_HALF_UP)))

    @classmethod
    def from_string(cls, s: str) -> "Money":
        """Створює суму з рядка на кшталт «12.50»."""
        if not isinstance(s, str):
            raise TypeError("s має бути рядком")
        try:
            value = Decimal(s.strip())
        except InvalidOperation:
            raise ValueError(f"некоректний формат суми: {s!r}") from None
        if not value.is_finite():
            raise ValueError(f"некоректний формат суми: {s!r}")
        return cls(int((value * 100).quantize(Decimal(1), ROUND_HALF_UP)))

    def to_float(self) -> float:
        """Сума в гривнях."""
        return self.kopecks / 100

    def __str__(self) -> str:
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Money) and self.kopecks == other.kopecks

    def __hash__(self) -> int:
        return hash(self.kopecks)
