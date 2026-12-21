from decimal import Decimal

import pytest

from modules.risk_management import (
    calculate_risk_amount,
    calculate_reward_risk_ratio
)

def test_risk_amount():
    result = calculate_risk_amount("10000", "1")

    assert result == Decimal("100")

def test_risk_amount_two_percentage():
    result = calculate_risk_amount("10000", "2")

    assert result == Decimal("200")

def test_invalid_risk_percentage():
    with pytest.raises(ValueError):
        calculate_risk_amount("10000", "101")

def test_reward_risk_ratio():
    result = calculate_reward_risk_ratio("100", "300")

    assert result == Decimal("3")