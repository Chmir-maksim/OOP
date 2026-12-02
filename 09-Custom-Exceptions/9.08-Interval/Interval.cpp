class InvariantError(Exception):
    pass


class Interval:
    def __init__(self, lo, hi):
        if lo > hi:
            raise InvariantError("lo не може бути більшим за hi")

        self.lo = lo
        self.hi = hi

    def shift(self, d):
        new_lo = self.lo + d
        new_hi = self.hi + d

        if new_lo > new_hi:
            raise InvariantError("Порушено інваріант")

        self.lo = new_lo
        self.hi = new_hi

    def widen(self, k):
        if k < 0:
            raise InvariantError("k не може бути від'ємним")

        new_lo = self.lo - k
        new_hi = self.hi + k

        if new_lo > new_hi:
            raise InvariantError("Порушено інваріант")

        self.lo = new_lo
        self.hi = new_hi

    def set_lo(self, x):
        if x > self.hi:
            raise InvariantError("Нижня межа більша за верхню")

        self.lo = x

    def __repr__(self):
        return f"Interval({self.lo}, {self.hi})"


interval = Interval(10, 20)

print(interval)

interval.shift(5)
print("Після shift:", interval)

interval.widen(3)
print("Після widen:", interval)

try:
    interval.set_lo(100)
except InvariantError as error:
    print("Помилка:", error)

print("Після помилки:", interval)
