class Bag:
    def __init__(self, elements=None):
        self.data = {}

        if elements:
            for element in elements:
                self.data[element] = self.data.get(element, 0) + 1

    def __getitem__(self, key):
        return self.data.get(key, 0)

    def __setitem__(self, key, value):
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")

        if value == 0:
            self.data.pop(key, None)
        else:
            self.data[key] = value

    def __len__(self):
        return sum(self.data.values())

    def __contains__(self, item):
        return self.data.get(item, 0) > 0

    def __add__(self, other):
        result = Bag()

        result.data = self.data.copy()

        for key, value in other.data.items():
            result.data[key] = result.data.get(key, 0) + value

        return result

    def __eq__(self, other):
        return isinstance(other, Bag) and self.data == other.data

    def __iter__(self):
        for item, count in self.data.items():
            for _ in range(count):
                yield item

    def __str__(self):
        return str(list(self))


bag1 = Bag(["a", "b", "a", "c"])
bag2 = Bag(["a", "b", "d"])

bag3 = bag1 + bag2

print(bag1["a"])
print(len(bag1))
print("a" in bag1)
print(bag3)
print(bag1 == bag2)

for item in bag3:
    print(item)
