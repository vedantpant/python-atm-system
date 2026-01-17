from src.accounts import SavingAccount
from src.exceptions import InvalidAmount, InsufficientFundsError
import pytest

def test_initial_balance():
    acc = SavingAccount(1000, 2)
    assert acc.get_balance() == 1000

def test_apply_interest():
    acc = SavingAccount(1000, 10)
    acc.apply_interest()
    assert acc.get_balance() == 1100

def test_withdraw_success():
    acc = SavingAccount(1000, 5)
    acc.withdraw(200)
    assert acc.get_balance() == 800

def test_withdraw_insufficient_funds():
    acc = SavingAccount(500, 5)
    with pytest.raises(InsufficientFundsError):
        acc.withdraw(1000)

def test_invalid_amount():
    acc = SavingAccount(1000, 5)
    with pytest.raises(InvalidAmount):
        acc.withdraw(-100)