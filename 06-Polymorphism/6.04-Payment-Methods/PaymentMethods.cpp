class Card:
    def pay(self, amount):
        fee = amount * 0.015
        return amount + fee, fee


class PayPal:
    def pay(self, amount):
        fee = amount * 0.03 + 5
        return amount + fee, fee


class Crypto:
    def pay(self, amount):
        fee = amount * 0.005
        return amount + fee, fee


def cheapest(methods, amount):
    return min(methods, key=lambda method: method.pay(amount)[0])


methods = [Card(), PayPal(), Crypto()]

for method in methods:
    charged, fee = method.pay(1000)
    print(type(method).__name__, "Комісія:", fee, "До сплати:", charged)

best = cheapest(methods, 1000)

print("Найдешевший спосіб:", type(best).__name__)
