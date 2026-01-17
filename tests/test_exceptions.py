import pytest
from src.exceptions import InvalidAmount, InsufficientFundsError

def test_invalid_amount_exception():
    with pytest.raises(InvalidAmount):
        raise InvalidAmount("Invalid")

def test_insufficient_funds_exception():
    with pytest.raises(InsufficientFundsError):
        raise InsufficientFundsError("Insufficient")