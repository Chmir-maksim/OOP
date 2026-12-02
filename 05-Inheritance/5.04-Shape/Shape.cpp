class Shape:
    def area(self):
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)


rectangle = Rectangle(5, 10)
square = Square(5)

print("Площа прямокутника:", rectangle.area())
print("Площа квадрата:", square.area())
