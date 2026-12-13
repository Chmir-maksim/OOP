"""Задача 1.8: товар."""
import math


def _check_percent(p: float) -> float:
    """Перевіряє відсоток знижки (0..100)."""
    if isinstance(p, bool) or not isinstance(p, (int, float)):
        raise TypeError("знижка має бути числом")
    if not 0 <= p <= 100:
        raise ValueError("знижка має бути в межах 0..100")
    return p


class Product:
    """Товар: назва, ціна і знижка у відсотках (за замовчуванням 0)."""

    def __init__(self, name: str, price: float, discount: float = 0) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name не може бути порожнім")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("price має бути числом")
        if not math.isfinite(price) or price < 0:
            raise ValueError("price не може бути від'ємною")
        self.name: str = name
        self.price: float = price
        self.discount: float = _check_percent(discount)

    def final_price(self) -> float:
        """Ціна за одиницю з урахуванням знижки."""
        return self.price * (1 - self.discount / 100)

    def set_discount(self, p: float) -> None:
        """Встановлює знижку 0..100 %."""
        self.discount = _check_percent(p)

    def total(self, qty: int) -> float:
        """Вартість qty одиниць зі знижкою."""
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("qty має бути цілим числом")
        if qty < 0:
            raise ValueError("qty не може бути від'ємною")
        return self.final_price() * qty
