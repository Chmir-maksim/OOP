"""Тести задачі 12.9."""

import pytest

from project.task_12_9.cached_rates import CachedRates
from project.task_12_9.fixed_rates import FixedRates
from project.task_12_9.money import Money

RATES = {("USD", "UAH"): 40.0, ("EUR", "UAH"): 45.0}


@pytest.mark.parametrize("provider", [FixedRates(RATES), CachedRates(FixedRates(RATES))])
def test_convert_with_any_provider(provider) -> None:
    """Той самий клієнтський код для обох реалізацій."""
    assert Money(10, "USD").convert("UAH", provider) == Money(400, "UAH")
    assert Money(0, "EUR").convert("UAH", provider) == Money(0, "UAH")
    assert Money(7, "UAH").convert("UAH", provider) == Money(7, "UAH")


def test_cache_counts_source_calls() -> None:
    """Повторний запит не звертається до джерела."""
    cached = CachedRates(FixedRates(RATES))
    assert cached.source_calls == 0
    Money(1, "USD").convert("UAH", cached)
    Money(2, "USD").convert("UAH", cached)
    assert cached.source_calls == 1
    Money(1, "EUR").convert("UAH", cached)
    assert cached.source_calls == 2


def test_invalid_data() -> None:
    """Невідома пара та недодатний курс."""
    with pytest.raises(ValueError):
        Money(1, "GBP").convert("UAH", FixedRates(RATES))
    with pytest.raises(ValueError):
        FixedRates({("USD", "UAH"): 0})
