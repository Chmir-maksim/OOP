class ReprMixin:
    def __repr__(self):
        attributes = ", ".join(
            f"{key}={value!r}"
            for key, value in self.__dict__.items()
        )
        return f"{self.__class__.__name__}({attributes})"


class EqMixin:
    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented

        return self.__dict__ == other.__dict__


class Point(ReprMixin, EqMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    def __init__(self, title, author):
        self.title = title
        self.author = author


p1 = Point(10, 20)
p2 = Point(10, 20)

b1 = Book("Python", "Максим")
b2 = Book("Python", "Максим")

print(repr(p1))
print(p1 == p2)

print(repr(b1))
print(b1 == b2)
