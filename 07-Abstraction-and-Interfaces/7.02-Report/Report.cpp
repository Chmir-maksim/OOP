from abc import ABC, abstractmethod


class Report(ABC):
    def build(self):
        result = [
            self.header(),
            *self.rows(),
            self.footer()
        ]
        return "\n".join(result)

    def header(self):
        return "===== ЗВІТ ====="

    @abstractmethod
    def rows(self):
        pass

    def footer(self):
        return "===== КІНЕЦЬ ЗВІТУ ====="


class SalesReport(Report):
    def __init__(self, sales):
        self.sales = sales

    def rows(self):
        return [
            f"{name}: {amount} грн"
            for name, amount in self.sales.items()
        ]

    def footer(self):
        total = sum(self.sales.values())
        return f"Загальна сума: {total} грн"


class InventoryReport(Report):
    def __init__(self, inventory):
        self.inventory = inventory

    def rows(self):
        return [
            f"{name}: {quantity} шт."
            for name, quantity in self.inventory.items()
        ]


sales = SalesReport({
    "Телефон": 15000,
    "Ноутбук": 30000,
    "Навушники": 2000
})

inventory = InventoryReport({
    "Мишка": 10,
    "Клавіатура": 5,
    "Монітор": 3
})

print(sales.build())
print()
print(inventory.build())
