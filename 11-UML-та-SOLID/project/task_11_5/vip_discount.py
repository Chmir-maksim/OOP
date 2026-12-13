"""VIP-клієнт."""

from project.task_11_5.discount import Discount


class VipDiscount(Discount):
    """Знижка VIP."""

    @property
    def rate(self) -> float:
        """20 %."""
        return 0.20
