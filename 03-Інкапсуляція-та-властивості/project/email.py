"""Задача 3.10: електронна адреса."""
from __future__ import annotations


class Email:
    """Електронна адреса з валідацією в сеттері."""

    def __init__(self, address: str) -> None:
        """Створює адресу; перевіряє формат."""
        self._address: str = ""
        self.address = address

    @property
    def address(self) -> str:
        """Повна адреса."""
        return self._address

    @address.setter
    def address(self, value: str) -> None:
        """Встановлює адресу: одна «@», непорожні частини, крапка в домені."""
        if not isinstance(value, str) or value.count("@") != 1:
            raise ValueError("Адреса має містити рівно одну '@'")
        user, domain = value.split("@")
        if not user or not domain:
            raise ValueError("Частини адреси не можуть бути порожніми")
        if "." not in domain or domain.startswith(".") or domain.endswith("."):
            raise ValueError("Домен має містити крапку всередині")
        self._address = value

    @property
    def user(self) -> str:
        """Частина до «@» (лише читання)."""
        return self._address.split("@")[0]

    @property
    def domain(self) -> str:
        """Частина після «@» (лише читання)."""
        return self._address.split("@")[1]
