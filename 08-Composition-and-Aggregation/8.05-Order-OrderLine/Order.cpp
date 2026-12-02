class OrderLine:
    def __init__(self, product, qty):
        self.product = product
        self.qty = qty

    def total(self):
        return self.product["price"] * self.qty


class Order:
    def __init__(self):
        self._lines = []

    def add(self, product, qty):
        if qty <= 0:
            raise ValueError("Кількість повинна бути більшою за нуль")

        for line in self._lines:
            if line.product == product:
                line.qty += qty
                return

        self._lines.append(OrderLine(product, qty))

    def total(self):
        return sum(line.total() for line in self._lines)

    def lines(self):
        return tuple(self._lines)


order = Order()

phone = {"name": "Телефон", "price": 15000}
mouse = {"name": "Мишка", "price": 500}

order.add(phone, 1)
order.add(mouse, 2)
order.add(phone, 1)

for line in order.lines():
    print(line.product["name"], "Кількість:", line.qty)

print("Загальна сума:", order.total(), "грн")
