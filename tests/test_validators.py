

from decimal import Decimal

import pytest
from utils.validators import (
    validate_non_empty_text,
    validate_positive_decimal,
    validate_non_negative_decimal,
    validate_choice
)

def test_valid_text():
    assert validate_non_empty_text(" GBPUSD ") == "GBPUSD"

def test_empty_text():
    with pytest.raises(ValueError):
        validate_non_empty_text(" ")

def test_positive_decimal():
    assert validate_positive_decimal("10.50") == Decimal("10.50")

def test_negative_amount():
    with pytest.raises(ValueError):
        validate_positive_decimal("-10")

def test_zero_amount():
    with pytest.raises(ValueError):
        validate_positive_decimal("0")

def test_non_negative_amount():

    
    assert validate_non_negative_decimal("0") == Decimal("0")
def test_valid_choice():

    assert validate_choice("buy", ["BUY", "SELL"]) == "BUY"

def test_invalid_choice():
    with pytest.raises(ValueError):
        validate_choice("HOLD", ["BUY", "SELL"])