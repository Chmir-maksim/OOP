"""Винятки контрактів."""


class ContractError(Exception):
    """Порушено передумову або післяумову."""

    def __init__(self, message: str, kind: str, function: str) -> None:
        """Зберегти опис, вид умови та назву функції."""
        super().__init__(f"{function} ({kind}): {message}")
        self.message = message
        self.kind = kind
        self.function = function
