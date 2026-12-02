class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("Стек порожній")

        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("Стек порожній")

        return self._items[-1]

    def size(self):
        return len(self._items)


stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("Верхній елемент:", stack.peek())
print("Розмір:", stack.size())

print("Видалений елемент:", stack.pop())
print("Новий розмір:", stack.size())

print("Є append:", hasattr(stack, "append"))
print("Є sort:", hasattr(stack, "sort"))
