class Inventory:
    def __init__(self):
        self._items = {}

    def add(self, name, qty):
        if qty <= 0:
            raise ValueError("Кількість повинна бути додатною")

        self._items[name] = self._items.get(name, 0) + qty

    def remove(self, name, qty):
        if qty <= 0:
            raise ValueError("Кількість повинна бути додатною")

        if name not in self._items or self._items[name] < qty:
            print("Недостатньо товару!")
            return

        self._items[name] -= qty

        if self._items[name] == 0:
            del self._items[name]

    def quantity(self, name):
        return self._items.get(name, 0)

    def items(self):
        return self._items.copy()


inventory = Inventory()

inventory.add("Телефон", 10)
inventory.add("Ноутбук", 5)
inventory.remove("Телефон", 3)

print(inventory.quantity("Телефон"))
print(inventory.items())
