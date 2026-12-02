class Time:
    def __init__(self, hours=0, minutes=0, seconds=0):
        self.total = hours * 3600 + minutes * 60 + seconds

    def __add__(self, other):
        return Time(0, 0, self.total + other.total)

    def __sub__(self, other):
        if self.total < other.total:
            raise ValueError("Час не може бути від'ємним")

        return Time(0, 0, self.total - other.total)

    def __eq__(self, other):
        return self.total == other.total

    def __lt__(self, other):
        return self.total < other.total

    def __str__(self):
        h = self.total // 3600
        m = (self.total % 3600) // 60
        s = self.total % 60

        return f"{h:02}:{m:02}:{s:02}"

    def __hash__(self):
        return hash(self.total)


t1 = Time(2, 30, 40)
t2 = Time(1, 20, 30)

print(t1 + t2)
print(t1 - t2)
print(t1 < t2)
