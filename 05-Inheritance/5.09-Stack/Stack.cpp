class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            raise IndexError("Стек порожній")

        return self.items.pop()

    def __len__(self):
        return len(self.items)


class LimitedStack(Stack):
    def __init__(self, max_size):
        super().__init__()
        self.max_size = max_size

    def push(self, item):
        if len(self.items) >= self.max_size:
            raise OverflowError("Стек переповнений!")

        super().push(item)


class CountingStack(Stack):
    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        super().push(item)
        self.push_count += 1


stack = LimitedStack(3)

stack.push(10)
stack.push(20)
stack.push(30)

print(stack.items)

counting = CountingStack()

counting.push(1)
counting.push(2)
counting.push(3)

print("Кількість push:", counting.push_count)
