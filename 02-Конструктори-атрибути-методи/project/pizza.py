"""Задача 2.9: піца."""
from typing import Optional


class Pizza:
    """Піца заданого розміру з добавками."""

    BASE_PRICES: dict[int, int] = {25: 100, 30: 130, 35: 160, 40: 190}
    TOPPING_PRICE: int = 10

    def __init__(self, size: int = 30, toppings: Optional[list[str]] = None) -> None:
        """Створює піцу; toppings=None дає новий порожній список (не спільний)."""
        if isinstance(size, bool) or size not in Pizza.BASE_PRICES:
            raise ValueError(f"size має бути одним із {sorted(Pizza.BASE_PRICES)}")
        self.size: int = size
        self.toppings: list[str] = []
        for t in toppings or []:
            self.add(t)

    def add(self, topping: str) -> "Pizza":
        """Додає добавку і повертає self (для ланцюжка викликів)."""
        if not isinstance(topping, str) or not topping.strip():
            raise ValueError("topping не може бути порожнім")
        self.toppings.append(topping)
        return self

    def price(self) -> int:
        """Ціна: базова за розміром + 10 за кожну добавку."""
        return Pizza.BASE_PRICES[self.size] + Pizza.TOPPING_PRICE * len(self.toppings)
