from src.base_account import BankAccount
from src.exceptions import (
    InvalidAmount,
InsufficientFundsError,
InvalidInterest
)

class SavingAccount(BankAccount):

    def __init__(self, initial_balance, interest_rate):
        super().__init__(initial_balance)
        if interest_rate <= 0:
            raise InvalidInterest('interest rate cannot be negative')
        self.__interest_rate = interest_rate * 0.01  # Convert percentage to decimal

    def apply_interest(self):
        interest = self._balance * self.__interest_rate
        self.deposit(interest)
        return self.get_balance()

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmount('amount cannot be negative')
        if amount > self._balance:
            raise InsufficientFundsError('insufficient funds')
        self._balance -= amount


class CurrentAccount(BankAccount):

    def __init__(self, initial_balance, overdraft_limit):
        super().__init__(initial_balance)
        if overdraft_limit <= 0:
            raise InvalidAmount('overdraft limit cannot be negative')
        self.__overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmount('amount cannot be negative')

        allowed_amount = self._balance + self.__overdraft_limit

        if amount > allowed_amount:
            raise InsufficientFundsError('insufficient funds')

        self._balance -= amount
        return self.get_balance()