from src.accounts import SavingAccount
from src.atm import ATM
from src.file_repository import FileAccountRepository

repo = FileAccountRepository()

account_id = "user_123"

account = SavingAccount(0, 5)
atm = ATM(account, repo, account_id)

atm.load_balance()
atm.deposit_cash(1000)
atm.withdraw_cash(300)

print(account.get_balance())
# account1 = SavingAccount(10000, 100)
# account2 = CurrentAccount(10000, 5000)
#
# print(account1.apply_interest())
# print(account2.withdraw(6000))
#
# accounts = [
#     SavingAccount(10000, 5),
#     CurrentAccount(10000, 5000)
# ]
#
# for account in accounts:
#     account.withdraw(2000)