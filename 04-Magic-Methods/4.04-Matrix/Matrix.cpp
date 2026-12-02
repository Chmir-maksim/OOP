class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

        if any(len(row) != self.cols for row in data):
            raise ValueError("Неправильна матриця")

    def __add__(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Розміри матриць не збігаються")

        result = []

        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)

        return Matrix(result)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Matrix([
                [value * other for value in row]
                for row in self.data
            ])

        if isinstance(other, Matrix):
            if self.cols != other.rows:
                raise ValueError("Неможливо перемножити матриці")

            result = []

            for i in range(self.rows):
                row = []
                for j in range(other.cols):
                    value = sum(
                        self.data[i][k] * other.data[k][j]
                        for k in range(self.cols)
                    )
                    row.append(value)
                result.append(row)

            return Matrix(result)

        return NotImplemented

    def __getitem__(self, index):
        if isinstance(index, tuple):
            i, j = index
            return self.data[i][j]

        return self.data[index]

    def __eq__(self, other):
        return isinstance(other, Matrix) and self.data == other.data

    def __str__(self):
        return "\n".join(str(row) for row in self.data)


m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])

print(m1 + m2)
print(m1 * 2)
print(m1 * m2)
print(m1[0][1])
print(m1[0, 1])
print(m1 == m2)
