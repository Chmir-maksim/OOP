def largest(items, key=None):
    if not items:
        raise ValueError("Список порожній")

    if key is None:
        key = lambda x: x

    return max(items, key=key)


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __lt__(self, other):
        return self.price < other.price

    def __repr__(self):
        return f"{self.name}: {self.price} грн"


class TypedList:
    def __init__(self, item_type):
        self.item_type = item_type
        self.items = []

    def append(self, item):
        if not isinstance(item, self.item_type):
            raise TypeError("Неправильний тип елемента")
        self.items.append(item)

    def __getitem__(self, index):
        return self.items[index]

    def __len__(self):
        return len(self.items)


print(largest([10, 50, 20]))
print(largest(["яблуко", "кавун", "банан"]))

products = [
    Product("Телефон", 15000),
    Product("Ноутбук", 30000),
    Product("Навушники", 2000)
]

print("Найдорожчий товар:", largest(products))

numbers = TypedList(int)

numbers.append(10)
numbers.append(20)

print(numbers[0])
print("Кількість:", len(numbers))

# numbers.append("текст")  # Викличе TypeError
