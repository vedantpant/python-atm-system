from unittest.mock import MagicMock

from src.accounts import SavingAccount
from src.atm import ATM

def test_atm_withdraw_calls_account():
    mock_account = MagicMock()
    mock_account.withdraw.return_value = 500

    mock_repo = MagicMock()
    account_id = "test_user"

    atm = ATM(mock_account, mock_repo, account_id)
    result = atm.withdraw_cash(100)

    mock_account.withdraw.assert_called_once_with(100)
    mock_repo.save_balance.assert_called_once_with(account_id, mock_account.get_balance())

def test_atm_show_balance():
    mock_account = MagicMock()
    mock_account.get_balance.return_value = 1000

    mock_repo = MagicMock()
    account_id = "test_user"

    atm = ATM(mock_account, mock_repo, account_id)
    assert atm.show_balance() == 1000

def test_atm_persists_balance():
    mock_repo = MagicMock()
    acc = SavingAccount(1000, 5)
    account_id = "test_user"

    atm = ATM(acc, mock_repo, account_id)
    atm.withdraw_cash(200)

    mock_repo.save_balance.assert_called_once_with(account_id, 800)

