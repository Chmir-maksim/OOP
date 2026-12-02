from functools import total_ordering


@total_ordering
class Version:
    def __init__(self, version):
        self.parts = tuple(map(int, version.split(".")))

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self.parts == other.parts

    def __lt__(self, other):
        return self.parts < other.parts

    def __hash__(self):
        return hash(self.parts)

    def __str__(self):
        return ".".join(map(str, self.parts))


versions = [
    Version("1.2.10"),
    Version("1.2.9"),
    Version("2.0.0"),
    Version("1.1.5")
]

for version in sorted(versions):
    print(version)
