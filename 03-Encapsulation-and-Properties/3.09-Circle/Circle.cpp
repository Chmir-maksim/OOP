class Circle:
    def __init__(self, radius):
        self._radius = radius
        self._area_cache = None
        self.compute_count = 0

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Радіус повинен бути додатним")

        if value != self._radius:
            self._radius = value
            self._area_cache = None

    @property
    def area(self):
        if self._area_cache is None:
            self._area_cache = 3.14159 * self._radius ** 2
            self.compute_count += 1

        return self._area_cache


circle = Circle(5)

print(circle.area)
print(circle.area)
print("Обчислень:", circle.compute_count)

circle.radius = 10

print(circle.area)
print("Обчислень:", circle.compute_count)
