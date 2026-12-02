class Polynomial:
    def __init__(self, coefficients):
        self.coefficients = coefficients

        while len(self.coefficients) > 1 and self.coefficients[-1] == 0:
            self.coefficients.pop()

    @property
    def degree(self):
        return len(self.coefficients) - 1

    def __add__(self, other):
        size = max(len(self.coefficients), len(other.coefficients))

        result = []

        for i in range(size):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a + b)

        return Polynomial(result)

    def __mul__(self, other):
        result = [0] * (len(self.coefficients) + len(other.coefficients) - 1)

        for i, a in enumerate(self.coefficients):
            for j, b in enumerate(other.coefficients):
                result[i + j] += a * b

        return Polynomial(result)

    def __call__(self, x):
        result = 0

        for coefficient in reversed(self.coefficients):
            result = result * x + coefficient

        return result

    def __str__(self):
        terms = []

        for power, coefficient in enumerate(self.coefficients):
            if coefficient == 0:
                continue

            if power == 0:
                terms.append(str(coefficient))
            elif power == 1:
                terms.append(f"{coefficient}x")
            else:
                terms.append(f"{coefficient}x^{power}")

        return " + ".join(terms) if terms else "0"


p1 = Polynomial([1, 0, 2])
p2 = Polynomial([3, 1])

print(p1)
print(p1 + p2)
print(p1 * p2)
print(p1(2))
print(p1.degree)
