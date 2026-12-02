from collections.abc import Sequence


class Countdown(Sequence):
    def __init__(self, n):
        if n < 0:
            raise ValueError("Число не може бути від'ємним")

        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        values = list(range(self.n, 0, -1))
        return values[index]


countdown = Countdown(5)

print("Елементи:", list(countdown))
print("Довжина:", len(countdown))
print("Є число 3:", 3 in countdown)
print("Індекс числа 4:", countdown.index(4))
print("Кількість числа 2:", countdown.count(2))
