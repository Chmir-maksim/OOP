"""Винятки інваріантів."""


class InvariantError(Exception):
    """Операція порушила б інваріант lo <= hi."""

    def __init__(self, lo: float, hi: float, operation: str) -> None:
        """Зберегти заборонені межі та назву операції."""
        super().__init__(f"{operation}: порушено lo <= hi (lo={lo}, hi={hi})")
        self.lo = lo
        self.hi = hi
        self.operation = operation
