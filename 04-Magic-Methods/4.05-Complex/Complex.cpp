class Complex:
    def __init__(self, real, imag=0):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = Complex(other)

        return Complex(
            self.real + other.real,
            self.imag + other.imag
        )

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = Complex(other)

        return Complex(
            self.real - other.real,
            self.imag - other.imag
        )

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = Complex(other)

        return Complex(
            self.real * other.real - self.imag * other.imag,
            self.real * other.imag + self.imag * other.real
        )

    def __abs__(self):
        return (self.real ** 2 + self.imag ** 2) ** 0.5

    def conjugate(self):
        return Complex(self.real, -self.imag)

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = Complex(other)

        return self.real == other.real and self.imag == other.imag

    def __str__(self):
        return f"{self.real} + {self.imag}i"


c = Complex(3, 4)

print(c + 2)
print(2 + c)
print(c - 2)
print(c * 2)
print(abs(c))
print(c.conjugate())
